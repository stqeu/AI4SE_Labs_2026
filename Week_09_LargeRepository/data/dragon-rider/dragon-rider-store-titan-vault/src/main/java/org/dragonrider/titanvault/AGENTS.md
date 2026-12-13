# dragon-rider-store-titan-vault/src/main/java/org/dragonrider/titanvault

Package `org.dragonrider.titanvault`: connection and constants.

## Files
- `TitanVaultConnection` : Couchbase connection holder with fluent setters (nodes, credentials, connection string, environment,
  feature/property/audit bucket names and passwords, audit view); `initCluster`, `initFeatureBuckets`, `initPropertyBucket`,
  `initAuditBucket`, `getCluster`, `getFeaturesBucket`, `getPropertiesBucket`, `getAuditBucket`, `closeBuckets`, `disconnect`.
- `TitanVaultConstants` : Couchbase ports (8091, 8092, 11210, ...) and default bucket names / audit view name.

## Subfolders
- [mapper/](mapper/AGENTS.md) - document mappers
- [store/](store/AGENTS.md) - store implementations
