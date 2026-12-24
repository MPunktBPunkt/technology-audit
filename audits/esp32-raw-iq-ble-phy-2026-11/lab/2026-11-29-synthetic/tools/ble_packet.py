"""BLE 1M advertising packet construction — ground truth before any PHY decode.

CRC algorithm mirrors Scapy BTLE.compute_crc (Bluetooth Core LE CRC-24).
Whitening: LFSR x^7+x^4+1, init = channel_index | 0x40 (Core Spec Vol 6 Part B).
"""
from __future__ import annotations

import json
import struct
from dataclasses import asdict, dataclass
from pathlib import Path

ADV_AA = 0x8E89BED6
ADV_CRC_INIT = 0x555555


def _swapbits(a: int) -> int:
    v = 0
    for i in range(8):
        if a & (1 << (7 - i)):
            v |= 1 << i
    return v


def ble_crc24(pdu: bytes, init: int = ADV_CRC_INIT) -> bytes:
    """Return 3-byte little-endian CRC over PDU (header+payload), LSB-first air order."""
    state = (
        _swapbits(init & 0xFF)
        + (_swapbits((init >> 8) & 0xFF) << 8)
        + (_swapbits((init >> 16) & 0xFF) << 16)
    )
    lfsr_mask = 0x5A6000
    for byte in pdu:
        i = byte
        for _ in range(8):
            next_bit = (state ^ i) & 1
            i >>= 1
            state >>= 1
            if next_bit:
                state |= 1 << 23
                state ^= lfsr_mask
    return struct.pack("<I", state)[:3]


def whiten_bytes(data: bytes, channel_index: int) -> bytes:
    """Whiten PDU+CRC bytes for air (LSB-first bit stream via LFSR)."""
    lfsr = channel_index | 0x40
    out = bytearray()
    for byte in data:
        w = 0
        for bit_i in range(8):
            # LFSR output bit is MSB of 7-bit register (bit 6)
            out_bit = (lfsr >> 6) & 1
            # polynomial x^7 + x^4 + 1 → taps at 6 and 3 after shift convention used in BLE
            lfsr = ((lfsr << 1) | (((lfsr >> 6) ^ (lfsr >> 3)) & 1)) & 0x7F
            data_bit = (byte >> bit_i) & 1
            w |= (data_bit ^ out_bit) << bit_i
        out.append(w)
    return bytes(out)


def dewhiten_bytes(data: bytes, channel_index: int) -> bytes:
    return whiten_bytes(data, channel_index)  # XOR again


def bits_lsb_first(data: bytes) -> list[int]:
    bits: list[int] = []
    for b in data:
        for i in range(8):
            bits.append((b >> i) & 1)
    return bits


def bits_to_bytes(bits: list[int]) -> bytes:
    out = bytearray()
    for i in range(0, len(bits), 8):
        chunk = bits[i : i + 8]
        if len(chunk) < 8:
            break
        v = 0
        for j, bit in enumerate(chunk):
            v |= (bit & 1) << j
        out.append(v)
    return bytes(out)


@dataclass
class BleAdvVector:
    access_address: int
    channel_index: int
    pdu_header: bytes
    payload: bytes
    crc: bytes
    pdu_and_crc: bytes
    whitened_pdu_and_crc: bytes
    preamble: bytes
    air_bytes: bytes  # preamble + AA + whitened(PDU+CRC)
    air_bits: list[int]
    description: str

    def to_jsonable(self) -> dict:
        d = asdict(self)
        d["access_address"] = f"0x{self.access_address:08X}"
        d["pdu_header_hex"] = self.pdu_header.hex()
        d["payload_hex"] = self.payload.hex()
        d["crc_hex"] = self.crc.hex()
        d["pdu_and_crc_hex"] = self.pdu_and_crc.hex()
        d["whitened_pdu_and_crc_hex"] = self.whitened_pdu_and_crc.hex()
        d["preamble_hex"] = self.preamble.hex()
        d["air_bytes_hex"] = self.air_bytes.hex()
        d["n_air_bits"] = len(self.air_bits)
        # drop raw lists/bytes for JSON file (bits stored separately)
        for k in (
            "pdu_header",
            "payload",
            "crc",
            "pdu_and_crc",
            "whitened_pdu_and_crc",
            "preamble",
            "air_bytes",
            "air_bits",
        ):
            d.pop(k, None)
        return d


def build_adv_ind(
    adv_a: bytes,
    adv_data: bytes,
    channel_index: int = 37,
    tx_add: int = 0,
) -> BleAdvVector:
    """ADV_IND: PDU_Type=0, Length = 6 + len(adv_data)."""
    assert len(adv_a) == 6
    length = 6 + len(adv_data)
    # header: PDU_Type(4) | RFU(2) | TxAdd(1) | RxAdd(1) | Length(8)  — little-endian bytes
    hdr0 = (0 & 0xF) | ((tx_add & 1) << 6)
    hdr1 = length & 0x3F
    header = bytes([hdr0, hdr1])
    payload = adv_a + adv_data
    pdu = header + payload
    crc = ble_crc24(pdu, ADV_CRC_INIT)
    pdu_crc = pdu + crc
    whitened = whiten_bytes(pdu_crc, channel_index)
    # Preamble: if AA LSB==1 → 0x55 else 0xAA (Core Spec)
    preamble = bytes([0x55 if (ADV_AA & 1) else 0xAA])
    aa_le = struct.pack("<I", ADV_AA)
    air = preamble + aa_le + whitened
    return BleAdvVector(
        access_address=ADV_AA,
        channel_index=channel_index,
        pdu_header=header,
        payload=payload,
        crc=crc,
        pdu_and_crc=pdu_crc,
        whitened_pdu_and_crc=whitened,
        preamble=preamble,
        air_bytes=air,
        air_bits=bits_lsb_first(air),
        description="ADV_IND synthetic ground-truth vector",
    )


def verify_crc(pdu_and_crc: bytes, init: int = ADV_CRC_INIT) -> bool:
    pdu, crc = pdu_and_crc[:-3], pdu_and_crc[-3:]
    return ble_crc24(pdu, init) == crc


def save_vector(vec: BleAdvVector, out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "input_packet.json").write_text(
        json.dumps(vec.to_jsonable(), indent=2) + "\n", encoding="utf-8"
    )
    (out_dir / "input_bits.bin").write_bytes(
        bytes(vec.air_bits)
    )  # 0/1 per byte for clarity
    (out_dir / "air_bytes.bin").write_bytes(vec.air_bytes)
    (out_dir / "pdu_and_crc.bin").write_bytes(vec.pdu_and_crc)


def cross_check_scapy() -> None:
    """Optional: compare CRC with Scapy if installed."""
    try:
        from scapy.layers.bluetooth4LE import BTLE  # type: ignore
        from scapy.packet import Raw  # type: ignore
        from scapy.layers.bluetooth4LE import BTLE_ADV, BTLE_ADV_IND  # type: ignore
    except Exception as exc:  # noqa: BLE001
        print("scapy cross-check skipped:", exc)
        return
    adv_a = bytes.fromhex("ffeeddccbbaa")
    adv_data = bytes.fromhex("020106")
    our = build_adv_ind(adv_a, adv_data)
    pkt = BTLE() / BTLE_ADV() / BTLE_ADV_IND(AdvA="aa:bb:cc:dd:ee:ff", data=Raw(adv_data))
    scapy_raw = bytes(pkt)
    # scapy: AA + PDU + CRC (no preamble)
    assert scapy_raw[:4] == struct.pack("<I", ADV_AA)
    assert scapy_raw[4:-3] == our.pdu_and_crc[:-3]
    assert scapy_raw[-3:] == our.crc
    print("scapy CRC cross-check OK", our.crc.hex())


if __name__ == "__main__":
    cross_check_scapy()
    v = build_adv_ind(bytes.fromhex("ffeeddccbbaa"), bytes.fromhex("020106"))
    print(json.dumps(v.to_jsonable(), indent=2))
    print("crc_ok", verify_crc(v.pdu_and_crc), "n_bits", len(v.air_bits))
