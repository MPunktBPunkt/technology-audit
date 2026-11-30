<!-- assistenz prompt · pilot-prep · 2026-11-30 · not a knowledge SoT -->

# Prompt: ESP-IQ Capability Chain → Measurement Model → Phase 14 Analyzer

```yaml
prompt_type: pilot-prep
mode: native
family: esp32-iq-capture-viz / esp32-s3-tx-phy-playback
date: 2026-11-30
```

## Rolle

Du bist Audit-Assistent für `technology-audit` (und Querverweise in `ESP32.esp-iq`).
Du legst **Kampagnen-Skelette und Exit-Kriterien** an — keine fachliche Wahrheit, keine erfundenen Evidence-IDs, keine Maturity-Erhöhungen ohne Lab-/Desk-Beleg.

## Ziel

Die nächste Audit-Sequenz so vorbereiten, dass RX-/TX-Capability, Zigbee-Feasibility, Ambient-BLE-Gap und Measurement Model **abhängig korrekt** in den Phase-14 Analyzer münden — ohne A-2026-126 (Architecture) zu überschreiben.

## Kontext

- `docs/DOCUMENT-STANDARD.md`, `docs/METHODOLOGY.md`, `docs/EVIDENCE-CLAIM-MODEL.md`, `docs/PROMPT-CONTRACT.md`, `docs/REVIEW-CHECKS.md`
- `AGENTS.md` → `generated/retrieval/index.yaml` → bundles `topic-esp32-iq-capture-viz`, `topic-esp32-s3-tx-phy-playback`
- Vorgänger: A-2026-121 … A-2026-125; Architecture: **A-2026-126** `audits/esp32-iq-analyzer-2026-11/`
- Produkt-SoT (Links only): `ESP32.esp-iq` `docs/PHASE14-*.md`, `docs/evidence/phase14/`
- Vorlage: `templates/audit-campaign.md`

## Repo-Befund (Fakten über Dateien/Status — keine Domänen-Erfindung)

Datum: 2026-11-30

| audit_id | directory | Rolle heute |
|----------|-----------|-------------|
| A-2026-121 | `esp32-raw-iq-modem-capture-2026-11` | CAP16/SPEC RX lab |
| A-2026-122 | `esp32-raw-iq-ble-phy-2026-11` | BLE 1M PHY; controlled CRC FACT; ambient CRC **HYPOTHESIS** (`C-PHY-022`) |
| A-2026-123 | `esp32-s3-tx-phy-2026-11` | TX contracts / playback; scope limits on Polar/Tone elevation |
| A-2026-124 | `esp32-iq-capture-2026-11` | Host viz / IQCAP tool |
| A-2026-125 | `esp32-esp-iq-2026-11` | Hub IQ module CAP16/IQTX |
| **A-2026-126** | `esp32-iq-analyzer-2026-11` | **Phase-14 Analyzer architecture already recorded** (`C-AN-001…006`) |

**ID-Kollision:** Die Arbeitsgraph-Labels „A-126…A-130“ aus dem Plan kollidieren mit bestehendem **A-2026-126**. Stabile Zuordnung für neue Kampagnen:

| Plan-Label | Titel | Vorgeschlagene `audit_id` | Vorgeschlagene directory |
|------------|-------|---------------------------|--------------------------|
| A-126 | RX capability | **A-2026-127** | `esp32-rx-capability-2026-11` |
| A-127 | TX capability | **A-2026-128** | `esp32-tx-capability-2026-11` |
| A-128 | Zigbee feasibility | **A-2026-129** | `esp32-zigbee-iq-feasibility-2026-11` |
| A-129 | Ambient BLE gap | **A-2026-130** | `esp32-ambient-ble-gap-2026-11` |
| A-130 | Measurement Model | **A-2026-131** | `esp32-iq-measurement-model-2026-11` |
| Phase 14 Analyzer | Implementation / evidence vs A-126 arch | bleibt an **A-2026-126** + Produkt-Phases; keine zweite Architecture-Kampagne |

### Abhängigkeitsgraph (Plan → remapped IDs)

```text
A-2026-127 RX capability
       │
       ├──────► A-2026-129 Zigbee feasibility
       │
       └──────► A-2026-130 Ambient BLE gap
                       │
A-2026-128 TX capability ───┘
       │
       └──────► A-2026-129 Zigbee feasibility

A-2026-127 + A-2026-128 + A-2026-129 + A-2026-130
                    │
                    ▼
              A-2026-131 Measurement Model
                    │
                    ▼
         Phase 14 Analyzer (vs A-2026-126 arch + product PHASE14-*)
```

### Bereits bekannte Open Points (nur zitieren, nicht „schließen“)

- Ambient BLE full CRC: `C-PHY-022` HYPOTHESIS; Phase-13 Track B 480 snaps → 0 AA (`EVID-PHY-P13-AMBIENT`)
- Absolute RF Hz / dBm: UNKNOWN / rejected as calibrated truth (`C-AN-006`, Phase 12/13)
- Continuous ~80 MS/s host stream: REJECTED / must not assume (`C-AN-002`)
- Zigbee / 802.15.4: **kein** Sheet/Audit-Treffer im Repo → Start = feasibility desk, nicht FACT

## Aufgabe

1. **Nicht** A-2026-126 umwidmen. Architecture-Claims `C-AN-*` bleiben SoT für Analyzer-Struktur.
2. Für **A-2026-127…131** je ein Kampagnen-Skelett anlegen (`README.md` YAML + leere/minimal `claims.yaml` nur mit Platzhalter-Hinweis oder ohne Claims bis Evidence existiert).
3. Pro Kampagne festschreiben:
   - Leitfrage (1 Satz)
   - In/Out Scope
   - Dependencies (harte Gates aus dem Graph)
   - Exit-Kriterien-Tabelle (messbar; Desk vs Lab trennen)
   - Welche Vorgänger-Claims/Evidence gelesen werden müssen (IDs, keine Pfad-only-Zitate)
4. Ausführungsreihenfolge erzwingen:
   - **Wave 1 (parallel):** A-2026-127 RX capability, A-2026-128 TX capability
   - **Wave 2 (nach Wave-1 Exit):** A-2026-129 Zigbee feasibility **und** A-2026-130 Ambient BLE gap
   - **Wave 3:** A-2026-131 Measurement Model (nur wenn 127–130 Exit oder explizit `BLOCKED`/`UNKNOWN` dokumentiert)
   - **Wave 4:** Phase-14 Analyzer Implementation/Evidence — gegen A-2026-126 + Measurement Model; keine neuen „calibrated dBm“ Claims ohne Calibration-Evidence
5. Nach strukturellen Edits: `python3 tools/ta-assist index` und `python3 tools/ta-assist check`.
6. Retrieval-Antworten müssen `current.status` / `open_points` / `next_evidence` / **rejected** / **unknowns** / **transfer_limits** mitliefern.

### Kampagnen-Leitfragen (Startpunkte — schärfen, nicht aufblasen)

| ID | Leitfrage |
|----|-----------|
| A-2026-127 | Welche RX-Capabilities sind auf dem S3/CAP16/IQCAP-Pfad **reproduzierbar** (Band, Rate, Burst, energy detect) und welche sind REJECTED/UNKNOWN? |
| A-2026-128 | Welche TX-Capabilities sind lab-bewiesen vs. nur upstream-reported, und welche Contracts bleiben HYPOTHESIS? |
| A-2026-129 | Ist Zigbee/802.15.4-Decode oder -TX aus dem bestehenden IQ-Pfad **feasibility-positiv**, oder bleibt es desk-REJECT/UNKNOWN ohne Greenfield-Stack? |
| A-2026-130 | Was genau blockiert Ambient-BLE CRC (`C-PHY-022`), und welche Gap-Klassen (energy, AA, whitening, CRCInit, SNR) sind gemessen? |
| A-2026-131 | Welches Measurement-/Metadaten-Modell verbindet Capture→Views→Protocol ohne kalibrierte dBm/Hz-Lüge und ohne Continuous-Stream-Annahme? |

## Regeln

- A/B/C nicht vermischen; Technology Sheets ohne Host-/Board-Geheimnisse.
- Prefer Evidence-Nachzug an A-122/A-123 vor spekulativem Zigbee-Greenfield.
- Zigbee: zuerst Desk-Feasibility gegen bestehende CAP16/GFSK-Artefakte; kein neuer PHY-Stack ohne Gap-FACT.
- Ambient BLE: controlled CRC-PASS (Phase 12) **nicht** als Ambient-PASS umetikettieren.
- Analyzer UI darf relative dBFS / SelectionRange nutzen; absolute dBm/Hz nur mit Calibration-Evidence.
- Evidence-IDs nur aus existierenden Dateien oder als „Kandidat ohne ID“.

## Outputformat

1. Fünf Kampagnen-Skelette unter `audits/<directory>/` (README + optional claims stub)
2. Kurze Sequenz-Notiz (dieser Graph + Wave 1–4) — entweder im Prompt-Artefakt belassen oder als Abschnitt in A-2026-126 README „Follow-on chain“ (Links only)
3. Empfohlene Folge-Prompts: je Kampagne `evidence-update` nach Lab; `quality-review` vor Wave-3
4. Explizite **Nicht**-Liste: kein zweites Architecture-Audit; kein Continuous-80MS/s; kein kalibriertes dBm ohne Evidence

## Review-Checkliste

- `docs/REVIEW-CHECKS.md` C1–C6
- Abhängigkeiten im Graph eingehalten (129/130 nicht vor 127+128 Exit)
- A-2026-126 unverändert in seiner Architecture-Rolle
- `ta-assist check` clean; keine hand-edits an `generated/` oder `audits/INDEX.yaml`

## Verbote

- Keine Fakten erfinden, die nicht in den Input-Dateien stehen.
- Keine Evidence-IDs erfinden; fehlende IDs als „Kandidat ohne ID“ markieren.
- Unbekanntes als UNKNOWN kennzeichnen, nicht spekulieren.
- Ebene A/B/C nicht vermischen.
- Rohdaten nicht aus dem Ursprungsrepo hierher kopieren — nur Links und Claims.
- Technology Sheets enthalten keine projektspezifischen Host-/Feld-Details.
- A-2026-126 nicht löschen/umwidmen; Plan-Label „A-126 RX“ ist **nicht** die bestehende Architecture-Kampagne.
