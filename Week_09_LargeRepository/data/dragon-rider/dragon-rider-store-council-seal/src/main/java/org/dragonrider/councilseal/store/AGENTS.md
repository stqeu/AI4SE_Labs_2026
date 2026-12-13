# dragon-rider-store-council-seal/src/main/java/org/dragonrider/councilseal/store

Package `org.dragonrider.councilseal.store`: store implementations on top of `CouncilSealConnection`.
All logic lives in the core key/value base classes (`org.dragonrider.store.kv`).

## Files
- `RelicVaultCouncilSeal` : extends `KeyValueRelicVault<String>`; ctor `(CouncilSealConnection)` uses `JsonStringFeatureMapper`.
- `PropertyStoreCouncilSeal` : extends `KeyValuePropertyStore<String>`; ctor `(CouncilSealConnection)` uses `JsonStringPropertyMapper`.
- `package-info.java` : package javadoc.

No subfolders.
