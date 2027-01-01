# VER Etch API

## Method

| API | Direction | Parameters | Return | Source | F20 |
|-----|-----------|------------|--------|--------|-----|
| `ver_getVersion` | App→HU | none | `VersionInfo` (major, minor, revision structs in Kit L123) | SOURCE-CODE-FACT | **F20-MEASURED** |

Throws: `IllegalArgumentException`, `ServiceException`, `SecurityException`.

## Struct VersionInfo

| Field | Type |
|-------|------|
| major | int |
| minor | int |
| revision | int |

## OSS usage

| Repo | Usage |
|------|--------|
| AAIdrive | `CarProber.kt` — connectivity probe `ver_getVersion() != null` |
| iDriveLab | Decoder + captures; developer docs cite ~5 s keepalive |

JSON: [ver-api-matrix.json](ver-api-matrix.json).