# dragon-rider-store-willow-ledger/src/test/java/org/dragonrider/test/store

Tests on embedded HSQLDB (Spring `EmbeddedDatabaseBuilder`), mostly extending shared suites from dragon-rider-test.

## Files
- `WillowLedgerRelicVaultTest` / `WillowLedgerRelicVaultTestInitXml` / `WillowLedgerEmbedDataSourceStoreTest` : `RelicVaultTestSupport` on `TreasuryLedger` (schema-ddl.sql + ff-store.sql).
- `WillowLedgerRelicVaultPrefixTest` : same with `JdbcQueryBuilder("T_DRAGONRIDER_", "_01")` and ddl-prefix scripts.
- `WillowLedgerPropertyStoreTest` / `WillowLedgerPropertyStorePrefixTest` : `PropertyStoreTestSupport` on `CustodyLedger` (plain / prefixed tables).
- `WillowLedgerEventRepositoryTest` : `EventRepositoryTestSupport` on `AuditLedger`.
- `WillowLedgerXMLDataSourceStoreTest` : Spring runner with `applicationContext-jdbc-test.xml`; group/role/update tests.
- `WillowLedgerStoresCreateSchema` : `createSchema` tests, including DB schema `DRAGONRIDER` via `setDbSchema`.
- `TestWillowLedgerErrors` : stores without DataSource throw `IllegalStateException`.

## Subfolders
None.
