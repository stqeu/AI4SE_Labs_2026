# dragon-rider-core/src/main/java/org/dragonrider/core

Central domain types.

- `Feature` : feature flag (uid, enable, description, group, permissions, `ToggleDoctrine`, custom properties); `enable()`, `disable()`, `toggle()`, `toJson()`, `fromJson()`, `addProperty`, `getProperty`.
- `RelicVault` : feature store interface; CRUD (`create`, `read`, `readAll`, `update`, `delete`, `exist`), `enable/disable`, role grant/remove, group ops (`enableGroup`, `readGroup`, `addToGroup`, ...), `clear`, `importFeatures`, `createSchema`.
- `ToggleDoctrine` : strategy interface; `init(featureName, initParams)`, `getInitParams()`, `evaluate(featureName, RelicVault, ToggleContext)`.
- `ToggleContext` : key/value execution context passed to strategies; typed getters/putters (`getString`, `getInt`, `getDate`, `putBoolean`, ...).
- `package-info.java`.

No subfolders.
