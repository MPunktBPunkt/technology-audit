# MAP lifecycle (documented sequence)

Grades: BCA sequence = **SOURCE-DOCUMENTATION-FACT**. No F20 timing proof.

```mermaid
sequenceDiagram
  participant App as Connected App
  participant HU as BMW HU
  App->>HU: map_create()
  HU-->>App: _result_map_create(handle)
  App->>HU: map_initializeImport(handle, file, transferId, size)
  HU-->>App: _result_map_initializeImport(chunkSize)
  HU-->>App: map_onEvent(MAP_IMPORT_READY)
  loop chunks
    App->>HU: map_importData(seq, data)
  end
  HU-->>App: map_onEvent(MAP_IMPORT_DONE)
  App->>HU: map_finalizeImport(transferId)
  App->>HU: map_showOverlay(overlayId)
  App->>HU: map_setMode(mode)
  App->>HU: map_highlight(location)
  Note over App,HU: User browses via RHMI; selectAction → highlight
  App->>HU: map_hideOverlay / map_highlight(empty)
  App->>HU: map_remove(filename)
  App->>HU: map_dispose(handle)
```

**Abort path (Kit):** `map_abortImport` → expect `MAP_IMPORT_ABORT` event per BCA narrative (**SOURCE-DOCUMENTATION-FACT**).

**Parallel planes:** RHMI handles lists/buttons; MAP Etch moves geometry/overlays — do not merge without capture.