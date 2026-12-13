# dragon-rider-core/src/test/java/org/dragonrider/test/store

Feature store (`RelicVault`) tests.

- `CoreRelicVaultTestSupport` : abstract contract test (82 tests) for any `RelicVault`; subclasses implement `initStore()`. Reused by store modules.
- `InMemoryRelicVaultTest` : contract + XML loading for `InMemoryRelicVault`.
- `RelicLedgerCoreTest`, `RelicLedgerXmlTest`, `RelicLedgerPrefixTest` : contract on JDBC `RelicLedger` (HSQLDB; default, XML-initialized, prefixed tables).
- `RelicLedgerSchemaTest` : `createSchema()`; `RelicLedgerErrorTest` (17 tests) : SQL error paths (Mockito); `RelicLedgerTestInvalidData` : invalid rows (`ff-invalidstore.sql`).
- `JdbcFeatureDataSourceTest` : `JdbcUtils` close/rollback helpers with mocked JDBC objects.

No subfolders.
