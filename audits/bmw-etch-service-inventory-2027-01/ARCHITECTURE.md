# BCL / Etch / service architecture

Evidence-based stack (no invented services):

```text
Phone app
    │
    ▼
Physical transport (Bluetooth RFCOMM / USB / ENET / myBMW tunnel)
    │
    ▼
BCL framing (DATA → Etch port)
    │
    ▼
Etch RPC (single service: BMWRemoting)
    │
    ├── SAS — certificate, login, logout
    ├── VER / INFO — version & system info
    ├── AM — Connected menu placeholders
    ├── RHMI — remote UI session
    ├── CDS — vehicle / HMI context properties
    ├── AV — audio/video connection & player control
    └── MAP — map overlay import (no F20 capture in corpus)
```

**Not Etch:** Android MediaProjection, JPEG encoding, SAS PKCS#7 blobs (binary payloads only referenced by hash/length in audit).

**Handle rule:** `am_create`, `rhmi_create`, `cds_create`, `av_create`, `map_create` return **independent** handle namespaces — numeric equality is **not** coupling ([A-2026-201](../bmw-am-complete-2027-01/AM-RHMI-RELATION.md)).

**Cross-links:** BCL [A-2026-187](../mybmw-tunnel-sas-transport-2026-12/README.md), SAS [A-2026-186](../f20-sas-wire-dec-2026-idrivelab-gap/README.md).