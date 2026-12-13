# dragon-rider-store-willow-ledger

## Purpose
Relational (JDBC) persistence for dragon-rider using Spring `JdbcTemplate` ("WillowLedger"): a feature store,
a property store and an event repository (audit / feature usage) over a `DataSource`. Table names and SQL come from
core `JdbcQueryBuilder` (supports table prefix/suffix and DB schema).

## Main packages
- `org.dragonrider.willowledger.store` - the three stores.
- `org.dragonrider.willowledger.store.rowmapper` - Spring `RowMapper`s (ResultSet -> POJO).
- `org.dragonrider.willowledger.store.dto` - `HitCountDto`.

## Key classes
- `TreasuryLedger` : feature store (extends core `AbstractRelicVault`); features, roles and custom properties tables; groups; `createSchema()`.
- `CustodyLedger` : property store (extends core `AbstractPropertyStore`); `createSchema()`, `isTableExist()`.
- `AuditLedger` : event repository (extends core `AbstractEventRepository`); save/search events, hit counts, time series, purge.

## Entry points
Instantiate with a `DataSource` (`new TreasuryLedger(ds)`) or declare as Spring bean with `dataSource` property
(see test `applicationContext-jdbc-test.xml`). Optional `setQueryBuilder(...)` for prefixes/schema. Using a store without a DataSource throws `IllegalStateException`.

## Configuration and resources
- No main resources. Test SQL in `src/test/resources`: `ff-store.sql` (data), `ddl-prefix-schema.sql` / `ddl-prefix-data.sql`
  (prefixed `T_DRAGONRIDER_*_01` tables), `schemanamed-ff-store.sql` (data in schema `DRAGONRIDER`), Spring XML context.
  The base DDL `schema-ddl.sql` is referenced from the classpath but not present in this module.

## Dependencies (pom.xml)
- dragon-rider: `dragon-rider-core`, `dragon-rider-test` (test).
- External: `spring-jdbc`, `spring-context`; test: junit, hsqldb, spring-test, jcl-over-slf4j, logback-classic.

## Used by
No other in-repo module depends on it.

## Subfolders
- [src/](src/AGENTS.md)
