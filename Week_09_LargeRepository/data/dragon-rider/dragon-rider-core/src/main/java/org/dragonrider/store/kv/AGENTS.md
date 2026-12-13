# dragon-rider-core/src/main/java/org/dragonrider/store/kv

Generic key/value store bases reused by store modules (driver + mapper pattern).

- `KeyValueDriver<K, V>` : interface; `existKey`, `getValue`, `putValue`, `deleteKey`, feature/property key naming and registry (`registerFeature`, `getFeatureList`, ...), event keys (`getHitCountKey`, `getMissKey`, `getAuditTrailKey`).
- `KeyValueRelicVault<V>` : abstract `RelicVault` using a driver and `FeatureMapper<V>`.
- `KeyValuePropertyStore<V>` : `PropertyStore` using a driver and `PropertyMapper<V>`.
- `KeyValueEventRepository<V>` : `EventRepository` (audit + hit counts) on top of a driver.

No subfolders.
