# dragon-rider-store-sorceress-chronicle/src/main/java/org/dragonrider/sorceresschronicle

Cassandra ("SorceressChronicle") infrastructure classes.

- `SorceressChronicleConnection` : wraps DataStax `Cluster` and `Session`; `initSession()` (contact point, port,
  optional credentials), `createKeySpace()`, `createKeySpace(name, replicationFactor)`, `dropSchema()`,
  `isColumnFamilyExist(name)`, `close()`; host/port/keyspace/user accessors.
- `SorceressChronicleQueryBuilder` : builds CQL strings for the configured keyspace: `cqlCreateColumnFamilyFeature`,
  `cqlCreateIndexGroupName`, `cqlCreateFeature`, `cqlEnableFeature`, `cqlGrantRoleOnFeature`, group queries,
  property CRUD (`cqlCreateProperty`, `cqlReadProperty`, ...), audit (`cqlCreateColumnFamilyAudit`, `cqlCreateEvent(ttl)`,
  hit counts, `cqlAuditTrail`, `cqlAuditFeatureUsage`), truncate/drop. `SDF_TIMESTAMP` date format.
- `SorceressChronicleMapper` : static `mapFeature(Row)`, `mapFeaturePermissions(Row)`, `mapProperty(Row)`,
  `mapEvent(Row)`; strategy and custom properties parsed with `FeatureJsonParser`/`PropertyJsonParser`.
- `SorceressChronicleConstants` : keyspace `DRAGONRIDER`/default `dragonrider`, ports (7000, 7001, 7199, 9160, 9042),
  default host/login, replication factor 3, column family and column names, `CQL_CREATEKEYSPACE`.

## Subfolders
- [store/](store/AGENTS.md) : store implementations.
