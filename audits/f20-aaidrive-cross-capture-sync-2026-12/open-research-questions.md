# Open research questions (post 30.12.2026 sync)

| ID | Question | Blocker |
|----|----------|---------|
| RQ-MIRROR-FRAME | Where do HUD mirror frames enter Etch on nomap F20? | `MIRROR_CAPTURE` + visible A→B content change |
| RQ-MIRROR-FRAME-NOTE | `CAP-20261230-161427` (labdbg `252342d`) re-measured 512/513 + CDS 50062; `frameStats.frames=0` — frames still open | iDriveLab lab-results-20261230-f20-screen-mirror-capture-161427.md |
| RQ-E22-ACK | Does F20 honor targetModel/targetState ACK chain? | Dedicated E22 field mission |
| RQ-515 | Is model 515 an AM projection or app-authored list? | AM↔515 timed correlation + remove/add test |
| RQ-STATE18-570 | State 18 / model 570 visibility | SETSTATE verify capture |
| RQ-VISIBLE | Runtime `VISIBLE` property on F20 | Property sweep during UI transitions |
| RQ-AV-YT-AUD | AV usage for YouTube/Audible on F20 | Longer capture windows |
| RQ-A2DP | AV grant → sustained A2DP media | Parallel phone BT snoop |
| RQ-IC-ENTIC | EntIC playlist/details HU effect | IC-focused field test |
| RQ-LISTINDEX | LISTINDEX / focusEvent causality | BCA-guided RHMI experiment |
| RQ-RESOURCE-INIT | rhmi_create/setResource when capture starts mid-session | Capture from cold connect |

Capability proposals (not applied): see iDriveLab `capability-update-proposed.json`.