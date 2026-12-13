# dragon-rider-store-sorceress-chronicle/src/main/java/org/dragonrider/sorceresschronicle/store

- `RelicVaultSorceressChronicle` : extends `AbstractRelicVault`; `createSchema` (features table + group index),
  `exist`, `enable`/`disable`, `create`, `read`, `readAll`, `update`, `delete`, role grant/remove, group ops, `clear`.
- `PropertyStoreSorceressChronicle` : extends `AbstractPropertyStore`; `createSchema`, `existProperty`,
  `createProperty`, `readProperty`, `deleteProperty`, `readAllProperties`, `listPropertyNames`, `clear`.
- `EventRepositorySorceressChronicle` : extends `AbstractEventRepository`; `saveEvent` (insert with TTL), `getEventByUUID`,
  feature/user/host/source hit counts, `getAuditTrail`, `searchFeatureUsageEvents`, `getFeatureUsageHistory`, purges.

No subfolders.
