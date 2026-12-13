# dragon-rider-store-titan-vault/src/main/java/org/dragonrider/titanvault/store

## Files
- `RelicVaultTitanVault` : feature store (extends `AbstractRelicVault`), uses the connection's feature bucket.
  Methods: `exist`, `create`, `read`, `readAll` (N1QL), `update`, `delete`, `enable`/`disable`, `grantRoleOnFeature`,
  `removeRoleFromFeature`, group ops (`existGroup`, `readGroup`, `readAllGroups`, `addToGroup`, `removeFromGroup`, `enableGroup`/`disableGroup`),
  `clear` (bucket flush); `createSchema` unsupported.
- `PropertyStoreTitanVault` : property store (extends `AbstractPropertyStore`), uses the property bucket; `existProperty`,
  `createProperty`, `readProperty`, `deleteProperty`, `readAllProperties` (N1QL), `listPropertyNames`, `clear`, `createSchema`.
- `EventRepositoryTitanVault` : stub; only `queryView(bucket, design, view)` printing view rows to stdout.

## Subfolders
None.
