# dragon-rider-store-willow-ledger/src/test/resources

## Files
- `ff-store.sql` : test data for `DRAGONRIDER_FEATURES`, `_ROLES`, `_CUSTOM_PROPERTIES`, `_PROPERTIES` tables.
- `ddl-prefix-schema.sql` : DDL for prefixed tables `T_DRAGONRIDER_{FEATURES,ROLES,CUSTOM_PROPERTIES,PROPERTIES,AUDIT}_01`.
- `ddl-prefix-data.sql` : test data for the prefixed tables.
- `schemanamed-ff-store.sql` : same data as ff-store.sql in schema `DRAGONRIDER` (not referenced by this module's tests).
- `applicationContext-jdbc-test.xml` : Spring context with embedded HSQL datasource (schema-ddl.sql + ff-store.sql), `TreasuryLedger` bean, `DragonRider` bean, transaction manager.

## Subfolders
None.
