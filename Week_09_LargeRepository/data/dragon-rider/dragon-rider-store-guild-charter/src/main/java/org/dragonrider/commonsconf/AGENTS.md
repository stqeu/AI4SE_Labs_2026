# dragon-rider-store-guild-charter/src/main/java/org/dragonrider/commonsconf

Package `org.dragonrider.commonsconf`.

## Files
- `PropertyStoreGuildCharter` : extends `AbstractPropertyStore` over a commons `Configuration` (`IllegalStateException`
  if unset). `existProperty` (`containsKey`), `createProperty` (`addProperty` with `asString()`, throws
  `PropertyAlreadyExistException`), `readProperty` (returns `EstateScroll`, throws `PropertyNotFoundException`),
  `deleteProperty`, `readAllProperties`, `listPropertyNames`, `clear`; `get/setConfiguration`.
- `DragonCharter` : extends `AbstractConfiguration` over a `PropertyStore`. `subset(prefix)` (copies matching props into
  `InMemoryPropertyStore`), `getProperties(key)`, `containsKey`, `addProperty`/`addPropertyDirect` (via `PropertyFactory`),
  `setProperty`, `clearProperty`, `clear`, `getProperty`, `getKeys(prefix)`; typed getters (`getBoolean`, `getInt`,
  `getLong`, `getDouble`, `getBigDecimal`, `getString`, `getList`, `getStringArray`, ...); list delimiter `,`.

No subfolders.
