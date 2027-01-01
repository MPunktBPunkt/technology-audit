# VER open questions

## P1

1. **SAS vs VER** — Capture from cold connect: first `ver_getVersion` vs first `sas_login` / authenticated AM on iDriveLab path.
2. **Version drift** — Does HU firmware change major/minor without app update? Regression guard via periodic field probe.

## P2

3. Map `VersionInfo` 5.3.0 to BaseCore / `am_registerApp` map key 0 (145?) — **INFERENCE** only until correlated capture.