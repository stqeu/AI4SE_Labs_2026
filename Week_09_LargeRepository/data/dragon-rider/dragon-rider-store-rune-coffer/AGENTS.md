# dragon-rider-store-rune-coffer

## Purpose
JCache (JSR-107, `javax.cache`) implementation of dragon-rider stores and cache. "RuneCoffer" is the project's
name for JCache. Works with any `CachingProvider` (tests use the JSR-107 RI and the Ehcache JCache provider).

## Main packages (src/main/java/org/dragonrider)
- `cache` : `DragonRiderRuneCofferManager` - `DRAGONRIDERCacheManager` on top of JCache.
- `store` : `RelicVaultRuneCoffer`, `PropertyStoreRuneCoffer` - stores backed by the manager's caches.

## Key classes
- `DragonRiderRuneCofferManager` : resolves a `CachingProvider` (by class name or `Caching.getCachingProvider()`),
  gets its `CacheManager` and creates caches `dragonriderFeatures` (`Cache<String, Feature>`) and
  `dragonriderProperties` (`Cache<String, Property>`), store-by-value, statistics off.
- `RelicVaultRuneCoffer` : feature store (CRUD, roles, groups) on the features cache.
- `PropertyStoreRuneCoffer` : property store on the properties cache.

## Entry points
Constructors taking a caching provider class name or a `DragonRiderRuneCofferManager`. No Spring/servlets.
Subclasses in other modules (e.g. store-ember-forge, store-storm-forge) build on these classes.

## Configuration and resources
- No main resources.
- Test resources: `dragon-rider.xml` (features + properties), `raven-roost.xml` (Ehcache config),
  `test-raven-roostProvider.xml` (features XML). `.gitignore` ignores `/target`.

## Dependencies (dragon-rider modules, from pom.xml)
- `dragon-rider-core`, `dragon-rider-test` (test). External: `cache-api` (JSR-107); test: `cache-ri-impl`,
  `ehcache`, `hazelcast`.

## Used by
`dragon-rider-herald-hall`, `dragon-rider-store-ember-forge`, `dragon-rider-store-storm-forge`.

## Subfolders
- [src/](src/AGENTS.md)
