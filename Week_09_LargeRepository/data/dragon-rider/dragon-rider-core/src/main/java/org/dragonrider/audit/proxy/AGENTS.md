# dragon-rider-core/src/main/java/org/dragonrider/audit/proxy

Decorators that publish audit events for every write operation, then delegate to the target store. Installed by `DragonRider.audit()`.

- `RelicVaultAuditProxy` : implements `RelicVault`; wraps a target feature store and publishes events (enable, disable, create, delete, update, group ops, ...) through the `DragonRider` event publisher; `getTarget()`.
- `PropertyStoreAuditProxy` : implements `PropertyStore`; same for property create/update/delete/clear; `getTarget()`.
- `package-info.java`.

No subfolders.
