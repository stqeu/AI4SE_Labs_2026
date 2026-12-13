# dragon-rider-core/src/main/java/org/dragonrider/audit/repository

Persistence of audit `Event`s and computation of usage statistics.

- `EventRepository` : interface; `saveEvent`, `getEventByUUID`, hit counts by feature/host/user/source, pie/bar charts, `getFeatureUsageHistory` (TimeSeriesChart), `searchFeatureUsageEvents`, `getAuditTrail`, `purgeFeatureUsage`, `purgeAuditTrail`, `createSchema`.
- `AbstractEventRepository` : builds Pie/Bar charts and total hit count from the abstract hit-count methods.
- `InMemoryEventRepository` : in-memory repository with bounded queue capacity per event series.
- `SettlementLedger` : JDBC repository on a `DataSource` (table DRAGONRIDER_AUDIT via `JdbcQueryBuilder`); `createSchema()` creates the audit table if missing.
- `package-info.java`.

No subfolders.
