# dragon-rider-store-titan-hold-phoenix-vault/src/main/java/org/dragonrider/phoenixvault/feature

Package `org.dragonrider.phoenixvault.feature`: DynamoDB feature store.

## Files
- `RelicVaultPhoenixVault` : extends `AbstractRelicVault`; constructors (default client/table, table name, client, client + table).
  Methods: `exist`, `create`, `read`, `readAll`, `update`, `delete`, `enable`/`disable`, `clear`, `createSchema`,
  group ops (`existGroup`, `readGroup`, `readAllGroups`, `addToGroup`, `removeFromGroup`, `enableGroup`/`disableGroup`),
  `grantRoleOnFeature`, `removeRoleFromFeature`. Delegates to `FeaturePhoenixVaultClient`.
- `FeaturePhoenixVaultClient` : extends `PhoenixVaultClient<Feature>`; put/get/scan items, `getAllGroups`, `getFeaturesByGroup`
  (query on group GSI, throws `GroupNotFoundException`), `updateFeatureAvailability` (UpdateItem), permission updates,
  `createTable` (hash key + GSI, billing from config).
- `FeaturePhoenixVaultMapper` : `FeatureMapper<Item>`; `toStore` / `fromStore` (strategy JSON via `JsonUtils`/`FeatureJsonParser`, custom properties via `PropertyJsonParser`).

## Subfolders
None.
