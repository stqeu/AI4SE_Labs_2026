# dragon-rider-core/src/test/java/org/dragonrider/test/audit

Tests for audit events, publication, proxies and event repositories.

- `AbstractEventRepositoryTest` : abstract contract test (16 tests) for any `EventRepository`; subclasses implement `initRepository()`. Reused by store modules.
- `InMemoryEventRepositoryTest` : runs the contract on `InMemoryEventRepository`.
- `SettlementLedgerTest` : runs the contract on JDBC `SettlementLedger` (HSQLDB, `schema-ddl.sql` + `ff-store.sql`).
- `SettlementLedgerSchemaTest`, `SettlementLedgerWithSchema` : `createSchema()` and named-schema (`named-schema-ddl.sql`) behaviour.
- `AuditBeanTest` : `Event`, `EventBuilder`, `EventQueryDefinition`, chart beans.
- `EventWorkerTest` : `EventWorker`/publisher behaviour (Mockito).
- `RelicVaultAuditProxyTest`, `PropertyStoreAuditProxyTest` : audit proxies over in-memory stores loaded from `dragonrider.xml`.

No subfolders.
