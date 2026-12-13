# dragon-rider-store-sorceress-chronicle

## Purpose
Apache Cassandra implementation of dragon-rider stores using the DataStax `cassandra-driver-core` (CQL).
"SorceressChronicle" is the project's name for Cassandra. Provides feature store, property store and
event repository (audit) on three column families: `features`, `properties`, `audit`.

## Main packages (src/main/java/org/dragonrider/sorceresschronicle)
- `sorceresschronicle` : connection, constants, CQL query builder, row mapper.
- `sorceresschronicle.store` : `RelicVaultSorceressChronicle`, `PropertyStoreSorceressChronicle`,
  `EventRepositorySorceressChronicle`.

## Key classes
- `SorceressChronicleConnection` : builds `Cluster`/`Session` (host, port, credentials), creates/drops keyspace.
- `SorceressChronicleQueryBuilder` : generates all CQL strings (create tables/index, CRUD, groups, roles, audit queries).
- `SorceressChronicleMapper` : maps CQL `Row` to `Feature`, `Property`, `Event`, roles (uses utils-json parsers).
- `SorceressChronicleConstants` : keyspace/port defaults (127.0.0.1, CQL 9042, replication 3), table/column names.

## Entry points
Store constructors `()` or `(SorceressChronicleConnection)`; each store has `createSchema()`.
No Spring config or servlets.

## Configuration and resources
- `src/main/resources/ddl-create.-cql.sql` : reference CQL DDL (keyspace, `features`, `properties`, `audit`) and sample inserts.
- Test resources: `dragon-rider.xml` (sample features), `sorceress-chronicle-test-queries.sql` (ad-hoc CQL samples).
- Tests start an embedded Cassandra via cassandra-unit (`EmbeddedSorceressChronicleServerHelper`).
- `.toDelete` : empty marker file at module root.

## Dependencies (dragon-rider modules, from pom.xml)
- `dragon-rider-core`, `dragon-rider-utils-json`, `dragon-rider-test` (test). External: `cassandra-driver-core`;
  test: `cassandra-unit`.

## Used by
No other in-repo module depends on it.

## Subfolders
- [src/](src/AGENTS.md)
