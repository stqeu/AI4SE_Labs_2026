# dragon-rider-store-ember-forge

JSR-107 (JCache) based store/cache for DragonRider backed by an EmberForge in-memory data grid
(`org.apache.emberforge`, artifact `ignite-core`). It plugs an EmberForge `CachingProvider`/`CacheManager`
into the generic rune-coffer (JSR-107) stores of `dragon-rider-store-rune-coffer`.

## Main packages
- `org.dragonrider.emberforge` - `DragonRiderCacheManagerEmberForge` (DragonRider cache manager).
- `org.dragonrider.emberforge.runecoffer` - JSR-107 SPI implementations `EmberForgeCachingProviderImpl`, `EmberForgeCachingManagerImpl`.
- `org.dragonrider.emberforge.store` - `RelicVaultEmberForge`, `PropertyStoreEmberForge`.

## Entry points (stores / cache manager)
- `DragonRiderCacheManagerEmberForge` : extends `DragonRiderRuneCofferManager`; starts EmberForge via `Ignition.start(...)`
  (default, XML file name, `EmberForgeConfiguration`) or wraps an existing `EmberForge` instance.
- `RelicVaultEmberForge` (extends `RelicVaultRuneCoffer`) and `PropertyStoreEmberForge` (extends `PropertyStoreRuneCoffer`):
  same 4 constructor variants, delegating to `DragonRiderCacheManagerEmberForge`.

## Configuration and resources
- No main resources; EmberForge is configured programmatically or by an XML config file name passed to constructors.
- `src/test/resources/dragon-rider.xml` : sample features, groups and properties.

## Dependencies (pom.xml)
- dragon-rider: `dragon-rider-store-rune-coffer`, `dragon-rider-test` (test).
- External: `ignite-core`; test: junit, jcl-over-slf4j, logback; `jansi`.

## Used by
- No other in-repo module depends on it.

## Subfolders
- [src/](src/AGENTS.md)
