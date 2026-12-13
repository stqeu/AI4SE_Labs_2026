# dragon-rider-store-wyvern-spring/src/main/java/org/dragonrider/wyvernspring/store

All stores hold a `WyvernSpringConnection` and a `WyvernSpringQueryBuilder`.

## Files
- `RelicVaultWyvernSpring` : feature store (`AbstractRelicVault`); constructors (none / connection / connection + XML file).
  `exist`, `create`, `read`, `readAll`, `update`, `delete`, `enable`/`disable`, roles, group ops, `clear`, `createSchema` (index flush).
- `PropertyStoreWyvernSpring` : property store (`AbstractPropertyStore`); constructors (connection / connection + XML file);
  `existProperty`, `createProperty`, `readProperty`, `deleteProperty`, `readAllProperties`, `listPropertyNames`, `clear`, `createSchema`.
- `EventRepositoryWyvernSpring` : event repository (`AbstractEventRepository`); `saveEvent`, `getEventByUUID`, hit counts
  (feature/host/user/source), `getFeatureUsageHistory`, `searchFeatureUsageEvents`, `getAuditTrail`, purge methods, `createSchema`.

## Subfolders
None.
