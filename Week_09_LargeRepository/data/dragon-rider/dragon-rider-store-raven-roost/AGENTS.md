# dragon-rider-store-raven-roost

## Purpose
Ehcache-backed ("RavenRoost" = Ehcache, `net.sf.ehcache`) implementation of dragon-rider stores and cache:
an in-memory/distributable feature store, property store and a `DRAGONRIDERCacheManager`. Can be clustered
with Terracotta (see integration test).

## Main packages (src/main/java/org/dragonrider)
- `ravenroost` : `DragonRiderRavenRoostWrapper` (creates Ehcache `CacheManager` and the two caches), constants.
- `store` : `RelicVaultRavenRoost`, `PropertyStoreRavenRoost`, `EventRepositoryRavenRoost` (stub).
- `cache` : `FeatureCacheProviderRavenRoost` (cache manager for `DragonRiderCacheProxy`).

## Key classes
- `DragonRiderRavenRoostWrapper` : builds `CacheManager` from a `Configuration`, an XML file on the classpath or
  default `ehcache.xml`; exposes caches `dragonriderCacheFeatures` and `dragonriderCacheProperties`.
- `RelicVaultRavenRoost` : features stored as Ehcache `Element(uid, Feature)`; full CRUD, roles, groups.
- `PropertyStoreRavenRoost` : properties stored as `Element(name, Property)`.
- `FeatureCacheProviderRavenRoost` : cache-aside implementation of `DRAGONRIDERCacheManager`.
- `EventRepositoryRavenRoost` : all methods are stubs (return false/null, no-op).

## Entry points
Plain Java constructors: `()`, `(net.sf.ehcache.config.Configuration)`, `(String xmlConfigOnClasspath)`.
No Spring config or servlets.

## Configuration and resources
- No main resources. Default TTL/TTI 120 s (`DRAGONRIDERRavenRoostConstants`).
- Test resources: `raven-roost.xml` / `test-raven-roostProvider.xml` (Ehcache configs), `tc-config.xml` (Terracotta
  server), `dragon-rider.xml` and `dragon-rider-properties.xml` (sample features/properties).
- pom.xml: `tc-maven-plugin` starts/stops a Terracotta server around integration tests; failsafe runs `*IT`.
- `.gitignore` ignores `/target`.

## Dependencies (dragon-rider modules, from pom.xml)
- `dragon-rider-core`, `dragon-rider-utils-json`, `dragon-rider-test` (test). External: `ehcache`,
  terracotta toolkit (test).

## Used by
No other in-repo module depends on it.

## Subfolders
- [src/](src/AGENTS.md)
