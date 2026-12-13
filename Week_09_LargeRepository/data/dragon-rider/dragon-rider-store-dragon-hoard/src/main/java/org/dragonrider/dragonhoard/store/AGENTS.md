# dragon-rider-store-dragon-hoard/src/main/java/org/dragonrider/dragonhoard/store

Package `org.dragonrider.dragonhoard.store`: store implementations using `DragonHoardConnection` + views.

## Files
- `RelicVaultDragonHoard` : extends `AbstractRelicVault`. Implements `exist`, `read`, `readAll`, `create`, `update`,
  `delete`, `enable`/`disable` (via `updateStatus`), roles (`grantRoleOnFeature`, `removeRoleFromFeature`),
  groups (`existGroup`, `readAllGroups`, `readGroup`, `enableGroup`, `disableGroup`, `addToGroup`, `removeFromGroup`),
  `clear`, `createSchema`; document helpers `getFeatures`, `getFeature`, `createFeature`, `updateFeature`, `removeFeature`.
- `PropertyStoreDragonHoard` : extends `AbstractPropertyStore`. `existProperty`, `createProperty`, `readProperty`,
  `deleteProperty`, `readAllProperties`, `listPropertyNames`, `clear`, `createSchema`; document helpers.
- `EventStoreDragonHoard` : extends `AbstractEventRepository`. `saveEvent` (update or create by UUID),
  `getEventByUUID`; all hit-count / history / search / audit-trail / purge methods are "Not implemented"
  (return empty results or no-op).

No subfolders.
