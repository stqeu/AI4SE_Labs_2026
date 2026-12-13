# dragon-rider-store-titan-vault

## Purpose
Feature store and property store backed by Couchbase ("TitanVault", Couchbase `java-client` 2.x API).
Features and properties are stored as `JsonDocument`s in dedicated buckets; reads of all items use N1QL `SELECT *`.
Event repository is only a stub (`EventRepositoryTitanVault`).

## Main packages
- `org.dragonrider.titanvault` - `TitanVaultConnection` (cluster/bucket setup), `TitanVaultConstants`.
- `org.dragonrider.titanvault.mapper` - JSON document mappers.
- `org.dragonrider.titanvault.store` - `RelicVaultTitanVault`, `PropertyStoreTitanVault`, `EventRepositoryTitanVault`.

## Key classes
- `TitanVaultConnection` : fluent builder (`addNode`, `nodes`, `userName`, `password`, bucket names/passwords, `auditView`,
  `titanvaultEnvironment`); `initCluster()` from connection string, node list or default; opens feature/property/audit buckets; `disconnect()`.
- `RelicVaultTitanVault` : extends core `AbstractRelicVault`; CRUD, enable/disable, groups, roles, `clear()` (bucket flush); `createSchema()` throws `UnsupportedOperationException`.
- `PropertyStoreTitanVault` : extends core `AbstractPropertyStore`; CRUD, list, clear.
- `FeatureTitanVaultMapper` / `PropertyTitanVaultMapper` : `Feature`/`Property` <-> `JsonDocument` using utils-json parsers.

## Entry points
Construct a `TitanVaultConnection`, then `new RelicVaultTitanVault(conn)` / `new PropertyStoreTitanVault(conn)` (see README.md for a Spring `@Bean` example).

## Configuration and resources
- `README.md` : usage, required buckets (flushable) and primary-index N1QL statements.
- Default bucket names (`TitanVaultConstants`): `dragonriderFeatures`, `dragonriderProperties`, `dragonriderAudit`.
- Test resource `dragon-rider.xml` : sample features/properties.

## Dependencies (pom.xml)
- dragon-rider: `dragon-rider-core`, `dragon-rider-utils-json`, `dragon-rider-test` (test).
- External: Couchbase `java-client`, jcl-over-slf4j, logback-classic; test: junit.

## Used by
No other in-repo module depends on it.

## Subfolders
- [src/](src/AGENTS.md)
