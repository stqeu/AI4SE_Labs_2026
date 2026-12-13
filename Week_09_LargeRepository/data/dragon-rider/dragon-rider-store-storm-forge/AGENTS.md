# dragon-rider-store-storm-forge

## Purpose
Hazelcast-backed ("StormForge") implementation of the dragon-rider feature and property stores. It is a thin
specialisation of the JCache-based stores from `dragon-rider-store-rune-coffer`: it only supplies a
Hazelcast-backed JCache `CachingProvider`; all store logic is inherited.

## Main packages
- `org.dragonrider.stormforge` - `CacheManagerStormForge` (cache manager / caching-provider setup).
- `org.dragonrider.stormforge.store` - `RelicVaultStormForge` (feature store), `PropertyStoreStormForge` (property store).

## Key classes
- `CacheManagerStormForge` : extends `DragonRiderRuneCofferManager`; holds a Hazelcast `Config` (default
  `XmlConfigBuilder`, or classpath XML file via `ClasspathXmlConfig`), optionally sets system properties,
  `initCachingProvider()` starts a Hazelcast instance and creates a `HazelcastServerCachingProvider`.
- `RelicVaultStormForge` : extends `RelicVaultRuneCoffer`; constructors (default / XML file name / `Config`).
- `PropertyStoreStormForge` : extends `PropertyStoreRuneCoffer`; same constructor set plus one taking a `CacheManagerStormForge`.

## Entry points
Stores are instantiated directly (`new RelicVaultStormForge()`, `new PropertyStoreStormForge(...)`). No servlets or Spring config.

## Configuration and resources
- No main resources. Test resources: `storm-forge-config.xml` (Hazelcast config), `dragon-rider.xml` (sample features/properties), `logback.xml`.

## Dependencies (pom.xml)
- dragon-rider: `dragon-rider-store-rune-coffer`, `dragon-rider-test` (test).
- External: `hazelcast`; test: junit, jcl-over-slf4j, logback-classic, jansi.

## Used by
No other in-repo module depends on it.

## Subfolders
- [src/](src/AGENTS.md)
