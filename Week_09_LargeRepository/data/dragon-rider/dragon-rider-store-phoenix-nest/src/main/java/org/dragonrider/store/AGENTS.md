# dragon-rider-store-phoenix-nest/src/main/java/org/dragonrider/store

- `RelicVaultPhoenixNest` : extends `AbstractRelicVault`; feature JSON at `KEY_FEATURE+uid`, ids in set `KEY_FEATURE_MAP`.
  `create`, `read`, `readAll`, `update`, `delete`, `enable`/`disable`, `grantRoleOnFeature`/`removeRoleFromFeature`,
  group ops (`readGroup`, `enableGroup`, `addToGroup`, `readAllGroups`, ...), `clear`. Can import an XML features file.
- `PropertyStorePhoenixNest` : extends `AbstractPropertyStore`; property JSON at `KEY_PROPERTY+name`, names in
  `KEY_PROPERTY_MAP`; `existProperty`, `createProperty`, `readProperty`, `deleteProperty`, `readAllProperties`,
  `listPropertyNames`, `clear`.
- `EventRepositoryPhoenixNest` : extends `AbstractEventRepository`; `saveEvent` serializes with Jackson `ObjectMapper`
  and `zadd`s into a sorted set keyed by day (`yyyyMMdd`) and action; `getEventByUUID`, hit-count queries
  (feature/host/user/source), `getFeatureUsageHistory`, `searchFeatureUsageEvents`, `getAuditTrail`, purge methods.
  `UPPER_LIMIT` = 50000 events per query.
- `package-info.java` : package javadoc.

No subfolders.
