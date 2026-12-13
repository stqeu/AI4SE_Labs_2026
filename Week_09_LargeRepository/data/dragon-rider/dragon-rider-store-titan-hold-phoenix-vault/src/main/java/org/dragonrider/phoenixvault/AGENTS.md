# dragon-rider-store-titan-hold-phoenix-vault/src/main/java/org/dragonrider/phoenixvault

Package `org.dragonrider.phoenixvault`: shared DynamoDB plumbing.

## Files
- `PhoenixVaultClient<T>` : abstract base; holds `AmazonDynamoDB`, `DynamoDB`, `Table`, key, billing mode, RCU/WCU.
  Constructor (deprecated) loads `PhoenixVaultConstants.CONFIG_FILE` from classpath if present (`loadProperties`).
  Methods: `getItem`, `deleteItem`, `tableExists`, `deleteTable`; abstract `createTable`, `get`, `put`, `getAll`, `notFoundException`, `loadProperties`.
- `PhoenixVaultConstants` : config keys (`dragonrider.store.phoenixvault.{feature,property}.table.*`), default table names
  (`dragonrider-features`, `dragonrider-properties`), GSI name `dragonrider-feature-groups`, attribute names, default RCU/WCU 5.

## Subfolders
- [feature/](feature/AGENTS.md) - feature store
- [property/](property/AGENTS.md) - property store
