# Lab: 2026-11-29 real RF (A-2026-122 Phase 6)

ESP32-S3 `.88` CAP16 while host `hci0` LE-advertises. Phase-5 pipeline only.

| Path | Role |
|------|------|
| `control/` | R0 Phase-5 repro @ `0a2fd40` |
| `capture/` | CAP16 `.raw` (int8 IQ pairs) |
| `metadata/` | per-capture JSON (CRC, rate, freq, sha) |
| `analysis/` | signal stats |
| `results/` | decode summaries (R1/R1b/R1c/R5–R7) |
| `hashes/sha256-key.json` | key capture digests |
| `tools/` | CAP client + campaign runners |

See [`../../REAL-RF-RESULT.md`](../../REAL-RF-RESULT.md).
