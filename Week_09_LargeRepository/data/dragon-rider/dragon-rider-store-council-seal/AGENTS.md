# dragon-rider-store-council-seal

Store implementation that persists DragonRider features and properties as key/values in a Consul
key/value store ("council seal"), via the `com.orbitz.consul` client (`consul-client`).

## Main packages
- `org.dragonrider.councilseal` - `CouncilSealConnection` (KeyValueDriver over Consul), `CouncilSealConstants` (key prefixes).
- `org.dragonrider.councilseal.store` - `RelicVaultCouncilSeal` (feature store), `PropertyStoreCouncilSeal` (property store).

## Key classes / entry points (stores)
- `CouncilSealConnection` : implements core `KeyValueDriver<String,String>`; get/put/delete keys, feature/property
  dictionaries (`DRAGONRIDER/FEATURES_DICTIONARY`, `DRAGONRIDER/PROPERTIES_DICTIONARY`), audit/hit/miss keys.
- `RelicVaultCouncilSeal` : extends core `KeyValueRelicVault<String>` with `JsonStringFeatureMapper`.
- `PropertyStoreCouncilSeal` : extends core `KeyValuePropertyStore<String>` with `JsonStringPropertyMapper`.

## Configuration and resources
- No main resources. Default connection is `Consul.builder().build()` (local agent).
- `src/test/resources/dragon-rider.xml` : sample features/groups/properties for tests.

## Dependencies (pom.xml)
- dragon-rider: `dragon-rider-core`, `dragon-rider-utils-json`, `dragon-rider-test` (test).
- External: `consul-client`, Jackson (annotations/core/databind/datatype-guava); test: junit, logback, `embedded-consul`.

## Used by
- No other in-repo module depends on it.

## Tests
- All test classes are `@Ignore`d: embedded-Consul tests (port 8800) and `*TestIT` tests needing a running Consul.

## Subfolders
- [src/](src/AGENTS.md)
