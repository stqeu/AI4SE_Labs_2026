# dragon-rider-core/src/main/java/org/dragonrider/store

Feature store (`RelicVault`) implementations and JDBC helpers.

- `AbstractRelicVault` : base class; enable/disable/group/role ops implemented via `read` + `update`, `importFeaturesFromXmlFile`, `importFeatures`, `toJson()`.
- `InMemoryRelicVault` : map-backed store (mostly for tests), loadable from XML file/stream (`setLocation`); keeps group index.
- `RelicLedger` : JDBC store on a `DataSource`; tables DRAGONRIDER_FEATURES, _ROLES, _CUSTOM_PROPERTIES; `createSchema()`, `createCustomProperties`, `update(query, params)`.
- `JdbcQueryBuilder` : builds all SQL (CREATE TABLE + CRUD) with configurable table prefix, suffix and schema; `getTableName*`, `sqlCreateTable*`.
- `JdbcStoreConstants` : static SQL query constants on DRAGONRIDER_* tables.
- `JdbcFeatureMapper` : `ResultSet` -> `Feature` (`mapFeature`).
- `JdbcEventMapper` : `ResultSet` -> `Event` (`mapEvent`).
- `package-info.java`.

## Subfolders
- [kv/](kv/AGENTS.md) : generic key/value store bases.
