# dragon-rider-store-rune-coffer/src/main/java/org/dragonrider/store

- `RelicVaultRuneCoffer` : extends `AbstractRelicVault`; uses `DragonRiderRuneCofferManager.getFeaturesCache()`;
  `create`, `read`, `readAll`, `update`, `delete`, `enable`/`disable`, `grantRoleOnFeature`/`removeRoleFromFeature`,
  group ops, `clear`.
- `PropertyStoreRuneCoffer` : extends `AbstractPropertyStore`; uses `getPropertiesCache()`; `existProperty`,
  `createProperty`, `readProperty`, `updateProperty`, `deleteProperty`, `readAllProperties`, `listPropertyNames`, `clear`.
- `package-info.java` : package javadoc.

No subfolders.
