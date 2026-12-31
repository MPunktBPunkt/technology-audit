# A-2026-199 — Opportunities from screen_mirror sources (iDriveLab)

Desk conclusions only — no new field claims.

## P0 — MIRROR-PIPELINE-VERIFY (field)

Goal: **wire + visible** causal chain, not an isolated “531 burst” metric.

```
F20:
  hmi.graphicalContext
       │
       └── 50062 / "Screen Mirroring"
                    │
                    ▼
             Handle 26 RHMI
                    │
                    ├── Permission UI (512/513)
                    │
                    └── focus / start
                           │
                           ▼
Phone:
  MediaProjection permission
          │
          ▼
  projection != null
          │
          ▼
  VirtualDisplay
          │
          ▼
  ImageReader
          │
          ▼
  Bitmap
          │
          ▼
  JPEG
          │
          ▼
  RaImageModel / model 531
          │
          ▼
  rhmi_setData(IMAGEDATA)
          │
          ▼
  Etch / Connected transport
          │
          ▼
  AAIdrive Research Capture
          │
          ├── BINARY_PAYLOAD
          ├── modelId=531
          ├── length / hash / frame stats
          │
          ▼
  F20 HU
          │
          ▼
  visible A → B → C change (HUMAN-OBSERVED + correlated)
```

| Step | Operator / capture | Pass criteria |
|------|----------------------|---------------|
| 0 | labdbg **≥252342d**, `CAPTURE_START` / `MIRROR_CAPTURE` **before** HU open | CDS **50062** in journal |
| 1 | HU → *Screen Mirroring* | Handle **26**, **512/513** as today |
| 2 | Phone → grant MediaProjection | `projection != null` (logcat / add-on); **no** Etch popup event (**REJECTED** path) |
| 3 | Phone UI **A → B → C** (fullscreen) | Distinct patterns timed |
| 4 | Wire | Repeated `BINARY_PAYLOAD` / `valueKind: bytes` on handle **26**, **modelId 531**, **≥2** distinct `sha256` |
| 5 | HU | Operator note: visible change aligned with A/B/C windows |

**Fail interpretation:** HU visible but no **531** bytes → transport **outside observed logger path** or wrong capture window — not “mirror broken” (see C-ADDON-SM-010, C-ADDON-SM-011).

Cross-ref: A-2026-198 [next-experiments.md § P0-1](../f20-rhmi-deep-audit-2026-12/next-experiments.md) — same gate, this diagram is the **named pipeline**.

Auxiliary: correlate logcat `ScreenMirroring` + `capture.jsonl` on handle **26**.

## P1 — iDrive Basic architecture opportunity (document only)

**Do not implement** by copying the add-on wholesale. The desk audit shows a **working reference architecture** for later Basic goals (fullscreen / camera / navi / remote image):

| Pattern (add-on) | Relevance to Basic |
|------------------|-------------------|
| `rhmi_getCapabilities()` → display size | Dynamic WIDTH/HEIGHT before IMAGEDATA |
| `RaImageModel` + `rhmi_setData(IMAGEDATA)` | Same Kit API as cover **456** / mirror-lab plan |
| JPEG compression + frame loop | Bandwidth / idle policy (cf. MapApp BT/USB qualities) |
| `ImageState` permission vs image visibility | State machine before live publisher |
| MediaProjection + VirtualDisplay lifecycle | Live path only; FGS holds token |

**Gate claim (normative):**

> **Basic fullscreen image transport = UNKNOWN**

until a **dedicated Basic F20 test** (`lab.idrive.basic`, authorized RHMI profile) proves the same IMAGEDATA chain — add-on SOURCE proves the pattern exists, not Basic entitlement or menu placement.

See iDriveLab [ID5-MIRROR-LAB-PROFILE-CONCEPT.md](https://github.com/MPunktBPunkt/iDriveLab/blob/main/docs/basic/ID5-MIRROR-LAB-PROFILE-CONCEPT.md).

## P2 — iDriveSim / desk

| Opportunity | Notes |
|-------------|--------|
| **liveMirrorBytes** when addon AM registers | Sim already models mirror source; feed JPEG loop from file or generator to validate HU preview path. |
| **Dual-handle sessions** | Music handle **24** + mirror handle **26** concurrently — matches F20 captures with Spotify background + mirror menu. |

## P3 — Not recommended now

| Item | Why skip |
|------|----------|
| Fork add-on into iDrive Basic APK | SAS/app-id policy and signing; keep separate package. |
| Re-audit SAS/tunnel (A-2026-186) | Closed; add-on reuses same `SecurityAccess` as AAIdrive. |
| Full Smartthings APK redistribution | Legal/build constraint; keep `external/` local + AAIdrive asset copy for DESCRIPTION forensics only. |

## AAIdrive host improvements (optional)

- Log add-on package Etch when `AddonsService` binds (today: logcat only).
- Document in lab README that **nomap** never runs `FrameUpdater` — mirror field tests must use **add-on** or **gmap** build explicitly.