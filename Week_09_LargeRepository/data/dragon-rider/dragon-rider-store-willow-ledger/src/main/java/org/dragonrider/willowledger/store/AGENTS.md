# dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store

Package `org.dragonrider.willowledger.store`: JDBC stores (Spring `JdbcTemplate` + core `JdbcQueryBuilder`).

## Files
- `TreasuryLedger` : feature store (`AbstractRelicVault`). `exist`, `create` (core feature + permissions + custom properties),
  `read`, `readAll`, `update`, `delete`, `enable`/`disable`, `grantRoleOnFeature`/`removeRoleFromFeature`,
  group ops (`existGroup`, `readGroup`, `readAllGroups`, `addToGroup`, `removeFromGroup`, `enableGroup`/`disableGroup`),
  `createSchema` (creates missing features/custom-properties/roles tables), `clear`, `setDataSource`, `get/setQueryBuilder`.
- `CustodyLedger` : property store (`AbstractPropertyStore`). `existProperty`, `createProperty`, `readProperty`,
  `updateProperty` (by name/value or Property), `deleteProperty`, `readAllProperties`, `listPropertyNames`, `clear`, `createSchema`, `isTableExist`.
- `AuditLedger` : event repository (`AbstractEventRepository`). `saveEvent`, `getEventByUUID`, hit counts by feature/host/user/source,
  `getFeatureUsageHistory` (`TimeSeriesChart`), `searchFeatureUsageEvents`, `getAuditTrail`, `purgeAuditTrail`, `purgeFeatureUsage`, `createSchema`.
- `package-info.java` : package javadoc (RelicVault persisted into RDBMS through JDBC).

## Subfolders
- [dto/](dto/AGENTS.md) - transfer objects
- [rowmapper/](rowmapper/AGENTS.md) - Spring row mappers
