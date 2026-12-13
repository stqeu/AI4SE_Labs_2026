# dragon-rider-store-raven-roost/src/main/java/org/dragonrider/store

- `RelicVaultRavenRoost` : extends `AbstractRelicVault`; features as `Element(uid, Feature)` in the features cache;
  `create`, `read`, `readAll`, `update`, `delete`, `enable`/`disable`, role grant/remove, group ops, `clear`.
- `PropertyStoreRavenRoost` : extends `AbstractPropertyStore`; `existProperty`, `createProperty`, `readProperty`,
  `updateProperty` (by value or object), `deleteProperty`, `readAllProperties`, `listPropertyNames`, `clear`.
- `EventRepositoryRavenRoost` : extends `AbstractEventRepository`; not implemented (methods return false/null).
- `package-info.java` : package javadoc.

No subfolders.
