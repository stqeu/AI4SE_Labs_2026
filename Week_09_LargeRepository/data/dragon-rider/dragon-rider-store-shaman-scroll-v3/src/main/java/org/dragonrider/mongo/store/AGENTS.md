# dragon-rider-store-shaman-scroll-v3/src/main/java/org/dragonrider/mongo/store

- `RelicVaultMongo` : extends `AbstractRelicVault`; `enable`/`disable`, `exist`, `read`, `create`, `delete`, `update`,
  `grantRoleOnFeature`/`removeRoleFromFeature`, group ops (`existGroup`, `readAllGroups`, `readGroup`, `enableGroup`,
  `addToGroup`, ...), `clear`, `createSchema`, `getFeaturesCollection`.
- `PropertyStoreMongo` : extends `AbstractPropertyStore`; `existProperty`, `createProperty`, `readProperty`,
  `updateProperty`, `deleteProperty`, `readAllProperties`, `listPropertyNames`, `clear`, `createSchema`.
- `EventRepositoryMongo` : extends `AbstractEventRepository`; `saveEvent` inserts a document, `createSchema`;
  hit counts/history/search/audit return empty objects, `getEventByUUID` returns null, purges are no-ops.
- `package-info.java` : package javadoc.

No subfolders.
