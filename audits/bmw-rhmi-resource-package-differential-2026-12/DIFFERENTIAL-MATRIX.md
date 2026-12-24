# Differential Matrix (comparison axes)

Epistemic cell tags: **CLOSED** · **PARTIAL** · **UNKNOWN** · **CONTRADICTORY**

| Axis | B3 AAIdrive Nov | AAIdrive labdbg F20 Dec | iDriveLab F20 | Basic F20 0.2.4 | Basic F20 ID5 0.2.8–10 (#25–#29) | Basic 7T + iDriveSim |
| --- | --- | --- | --- | --- | --- |
| Transport / session | RFCOMM relay B3 **CLOSED** | myBMW tunnel **CLOSED** | tunnel **CLOSED** | tunnel **CLOSED** | tunnel **CLOSED** | USB+emulator **CLOSED** |
| Auth | SAS TouchCommand **CLOSED** | SAS **CLOSED** | SAS **CLOSED** | SAS **CLOSED** | Spotify or Smartthings APP leaf **CLOSED** | stub/lab **PARTIAL** |
| AM register | 5 apps **CLOSED** | music + others **CLOSED** | iDriveLab entry **CLOSED** | am=1 **CLOSED** | lab.idrive.basic **CLOSED** | **CLOSED** |
| RHMI metadata | music H23 **CLOSED** | music **CLOSED** | lab/minimal **CLOSED** | basic **CLOSED** | lab.idrive.basic.rhmi vs music ref **PARTIAL** | basic **CLOSED** |
| rhmi_create | 23 **CLOSED** | journal **CLOSED** | varies **CLOSED** | 21 **CLOSED** | 21 **CLOSED** | **CLOSED** |
| DESCRIPTION id | e9e31c31 hit **CLOSED** | 92085 cached path **CLOSED** | own XML miss **CLOSED** | 615d1bed miss **CLOSED** | ID5 e9e31c31 **CLOSED** (#27 upload) | 7a68e6b5 sim OK **CLOSED** |
| TEXTDB | hit **CLOSED** | cached **CLOSED** | usually N/A minimal **NOT_APPLICABLE** | not sent **NOT_APPLICABLE** | 393 B uploaded #27 **CLOSED** | not required sim **NOT_APPLICABLE** |
| IMAGEDB | hit **CLOSED** | cached **CLOSED** | N/A minimal | not sent | 162483 B uploaded #27 **CLOSED** | N/A |
| checkResource | all true H23 **CLOSED** | helper-only log **PARTIAL** | miss **CLOSED** | miss BOOL **CLOSED** | MISS #27 / CACHED #28–29 **CLOSED** | sim accept **CLOSED** |
| setResource | 0× wire **CLOSED** | 0× fail **CLOSED** | fail **CLOSED** | fail DESC **CLOSED** | OK×3 #27; fail #25/#26 ST **CLOSED** | OK sim **CLOSED** |
| initialize | yes H23 **CLOSED** | yes **CLOSED** | blocked **CLOSED** | not reached **CLOSED** | OK #27–29 **CLOSED** | ready **CLOSED** |
| Runtime UI | NP spine active **CLOSED** | setData music **CLOSED** | blocked | blocked | Handler fail; no READY **CLOSED** | menu sim **CLOSED** |
| Documented freigabe | OEM package **INFERENCE** | same **INFERENCE** | none **CLOSED** | none **CLOSED** | digest-bound upload **INFERENCE** | n/a **NOT_APPLICABLE** |

### Earliest Basic vs reference deviation (F20)

**CLOSED:** first observable gap is `_result_rhmi_checkResource` **false** for Basic DESCRIPTION (cache miss), then immediate `_result_rhmi_setResource` **failed** — before any TEXTDB/IMAGEDB logic runs (`C-RPKG-008`).

### Explanations for DESCRIPTION reject

| Explanation | Supported? | Evidence |
| --- | --- | --- |
| Wrong Etch sequencing | **Rejected** for Basic 0.2.4 | miss → setResource matches kit pattern |
| Missing TEXTDB/IMAGEDB first | **Rejected** | only DESCRIPTION in profile |
| HU cache miss (expected) | **Yes** | BOOL false |
| Digest / whitelist reject on upload | **Inference** | desk MATCH/NO_MATCH; #25 fail / #27 OK (`C-RPKG-H01`) |
| SAS login not reached | **Rejected** | AUTHENTICATED in reports |