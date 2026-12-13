# dragon-rider-store-storm-forge/src/main/java/org/dragonrider/stormforge/store

Package `org.dragonrider.stormforge.store`: store implementations; all logic inherited from rune-coffer stores.

## Files
- `RelicVaultStormForge` : feature store, extends `RelicVaultRuneCoffer`; constructors: default, (XML config file name, system Properties), (Hazelcast `Config`, Properties); private ctor with `CacheManagerStormForge`.
- `PropertyStoreStormForge` : property store, extends `PropertyStoreRuneCoffer`; same constructors, plus a public one taking `CacheManagerStormForge`.

## Subfolders
None.
