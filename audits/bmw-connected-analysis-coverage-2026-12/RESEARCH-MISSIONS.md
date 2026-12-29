# RESEARCH-MISSIONS

Derived from [GAPS.md](GAPS.md). **Desk documentation does not authorize execution.**

## P0

| Mission | Goal | Measures |
|---------|------|----------|
| E22-ACK-TARGET-STATE | combinedAction: setData(`targetModel`, stateId) then ack | HU state change, wire order |
| E22-VISIBLE-011 | Subscribe event **11**, param **23** | Journal + operator confirm |
| E22-STATE18-570-RENDER | List IMAGEDATA on **hmiState 18** / model **570** | HU visible vs wire-only |
| FS-IMAGE-001 | Single large IMAGEDATA frame | size, JPEG bytes, HU visible |
| FS-IMAGE-002 | Repeated IMAGEDATA frames | interval, drop count |
| FS-STREAM-001 | Controlled frame sequence (low FPS) | effective FPS, disconnect |

## P1

| Mission | Notes |
|---------|-------|
| LISTINDEX | RA param 1 + focusEvent 41 |
| FocusEvent | Programmatic list focus |
| Popup Event 1 → state 13 | Per DESCRIPTION |
| Popup Event 5 → state 19 | Overlay only (not mirror target) |
| Statusbar event 8 / model 638 | A-2026-195 |
| MultimediaInfo event 7 / 636-637 | IC-A |
| IC-B EntIC + event 7 | IC-B path |

## P2

Map import overlay; navigation linkAction (static/stationary); additional Known Apps digest checks; property runtime override matrix.

## P3

FS-STREAM-002 sustained FPS; FS-STREAM-003 focus loss; FS-STREAM-004 reconnect; load testing.

## Fullscreen mission metrics (all FS-*)

Record: frame size, JPEG size, resolution, timestamp, update interval, effective FPS, wire bytes, HU visible / dropped / disconnect. **Do not claim stream works until FS-STREAM-002+ MEASURED.**