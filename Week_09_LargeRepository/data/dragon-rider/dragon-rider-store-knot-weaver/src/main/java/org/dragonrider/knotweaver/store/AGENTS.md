# dragon-rider-store-knot-weaver/src/main/java/org/dragonrider/knotweaver/store

Package `org.dragonrider.knotweaver.store`: stores executing Cypher / node API inside `graphDb.beginTx()` transactions.

## Files
- `RelicVaultKnotWeaver` : extends `AbstractRelicVault` (~730 lines). `exist`, `read`, `readAll`, `create`, `update`,
  `delete`, `enable`/`disable`, `grantRoleOnFeature`/`removeRoleFromFeature`, groups (`existGroup`, `readGroup`,
  `enableGroup`, `disableGroup`, `addToGroup`, `removeFromGroup`, `readAllGroups`), `clear`, `createSchema`
  (unique constraints on feature `uid` and group `name`); `get/setGraphDb`.
- `PropertyStoreKnotWeaver` : extends `AbstractPropertyStore`. `existProperty`, `createProperty` (Cypher CREATE),
  `readProperty`, `updateProperty(name, value)` / `updateProperty(Property)`, `deleteProperty`, `readAllProperties`,
  `listPropertyNames`, `clear`, `createSchema`; `get/setGraphDb`.
- `package-info.java` : package javadoc.

No subfolders.
