# RHMI component property IDs

Central catalog for IDs cited across the six partial RHMI audits. **Etch** carries only `int propertyId` on `rhmi_setProperty`; semantic names come from BCA and are confirmed on F20 where noted.

| ID | Name (BCA `RhmiPropertyType`) | Evidence grade | Notes |
|----|------------------------------|----------------|-------|
| **1** | ENABLED | **SOURCE-DOCUMENTATION-FACT** (BCA `rhmi-resources.md`) + **F20-MEASURED** (toolbar State 23, `value=false` on imageId buttons) | [connected-analysis-desk](../bmw-rhmi-connected-analysis-desk-2026-12/claims.yaml), [post-ready](../bmw-rhmi-id5-post-ready-f20-2026-12/claims.yaml) |
| **2** | SELECTABLE | **SOURCE-DOCUMENTATION-FACT** + **F20-MEASURED** (paired with id 1 on 616–621) | Same partial audits |
| **3** | VISIBLE | **SOURCE-DOCUMENTATION-FACT** + **F20-MEASURED** (visibility overrides in desk + field list chrome) | connected-analysis; imagedata list rows |
| **6** | LIST_COLUMNWIDTH | **SOURCE-DOCUMENTATION-FACT** + **SOURCE-CODE-FACT** (AAIdrive `CustomActionsView`) | Desk claim C-194-*; not always present on F20 captures |
| **9** | WIDTH | **SOURCE-DOCUMENTATION-FACT** | Layout in XML; distinguish from `setData` payload sizing |
| **10** | HEIGHT | **SOURCE-DOCUMENTATION-FACT** | Same |
| **20** | X | **SOURCE-DOCUMENTATION-FACT** | Position overrides — sparse F20 examples |
| **21** | Y | **SOURCE-DOCUMENTATION-FACT** | Same |

## Wire map shape (Kit)

`RHMIApplicationEtch.setProperty` sends `Map` with key **`0`** → scalar value (SOURCE-CODE-FACT @ Kit). F20 jsonl decoders mirror this envelope.

## Not in this table

CDS property namespaces (`cds_*`) are unrelated — see [A-2026-200](../bmw-cds-complete-2027-01/CDS-PROPERTIES.md).

BCA may list additional RHMI property enums; only the IDs above are repeated across **multiple** RHMI partial audits or F20 rows. Expanding the table requires a dedicated harvest (OPEN: P2).