# IDriveConnectAddons AV mapping

Pin: `270032da`. Repository-wide search: **no** `av_*` Etch calls in Kotlin/Java sources.

## bimmerscrobbler

```
CDS ContentProvider (ENTERTAINMENT_MULTIMEDIA)
        ↓
MultimediaObserver (artist, album, title, source int)
        ↓
ScrobbleAnnouncer → Last.fm / Scrobble Droid intents
```

**Classification:** `SOURCE-CODE` — **CDS/Android only**. Not AV wire evidence. Aligns with [A-2026-200](../bmw-cds-complete-2027-01/README.md) entertainment properties, not `av_playerStateChanged`.

## Screen Mirror and other add-ons

Use **AM**, **RHMI**, **CDS**, **SAS** per [A-2026-202](../bmw-etch-service-inventory-2027-01/README.md); no multimedia Etch plane.

## Radio / Bluetooth metadata gap

Addons README/UI may claim car multimedia fields via CDS. **Radio** station metadata not observed in bimmerscrobbler path (CDS map keys: source, artist, album, title). Whether HU omits radio on CDS vs AAIdrive path is **UNKNOWN** — not proven as BMW AV limit without correlated HU+CDS+AV capture ([DISCREPANCIES.md](DISCREPANCIES.md)).