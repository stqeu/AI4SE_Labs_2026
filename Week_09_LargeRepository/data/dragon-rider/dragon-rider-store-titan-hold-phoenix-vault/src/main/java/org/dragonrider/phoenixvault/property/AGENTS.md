# dragon-rider-store-titan-hold-phoenix-vault/src/main/java/org/dragonrider/phoenixvault/property

Package `org.dragonrider.phoenixvault.property`: DynamoDB property store.

## Files
- `PropertyStorePhoenixVault` : extends `AbstractPropertyStore`; constructors (default client/table, table name, client, client + table).
  Methods: `existProperty`, `createProperty`, `readProperty`, `updateProperty(name, newValue)` (type-checks via `setValueFromString`),
  `deleteProperty`, `readAllProperties`, `listPropertyNames`, `clear`, `createSchema`.
- `PropertyPhoenixVaultClient` : package-private, extends `PhoenixVaultClient<Property<?>>`; put/get/scan, update value,
  `loadProperties` (table name, billing, RCU/WCU), `createTable` (hash key `name`).
- `PropertyPhoenixVaultMapper` : `PropertyMapper<Item>`; `toStore` / `fromStore` (rebuilds via `PropertyFactory`).

## Subfolders
None.
