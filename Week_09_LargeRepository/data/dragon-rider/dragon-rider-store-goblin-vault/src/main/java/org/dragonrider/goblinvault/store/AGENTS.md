# dragon-rider-store-goblin-vault/src/main/java/org/dragonrider/goblinvault/store

Package `org.dragonrider.goblinvault.store`: each class opens HBase connections per call via
`ConnectionFactory.createConnection(conn.getConfig())`.

## Files
- `RelicVaultGoblinVault` : extends `AbstractRelicVault`; `createSchema`, `exist`, `create`, `enable`, `disable`, `read`,
  `readAll`, `delete`, `update`, `clear`; `get/setConn`.
- `PropertyStoreGoblinVault` : extends `AbstractPropertyStore`; `createSchema`, `existProperty`, `createProperty`,
  `readProperty`, `deleteProperty`, `readAllProperties`, `listPropertyNames`, `clear`.
- `EventRepositoryGoblinVault` : extends `AbstractEventRepository`; `createSchema` (audit table), `saveEvent`,
  `getEventByUUID`, hit counts (feature/host/user/source), `getFeatureUsageHistory`, `searchFeatureUsageEvents`,
  `getAuditTrail`, `purgeAuditTrail` (scan with filters, delete); `purgeFeatureUsage` delegates to `purgeAuditTrail`.

No subfolders.
