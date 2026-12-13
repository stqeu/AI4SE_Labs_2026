# dragon-rider-store-storm-forge/src/main/java/org/dragonrider/stormforge

Package `org.dragonrider.stormforge`: Hazelcast cache manager.

## Files
- `CacheManagerStormForge` : extends `DragonRiderRuneCofferManager`; constructors (default `XmlConfigBuilder` config,
  classpath XML file name + system properties, or Hazelcast `Config`); `initCachingProvider()` creates a Hazelcast
  instance and a `HazelcastServerCachingProvider`; `getStormForgeConfig()` / `setStormForgeConfig()`.

## Subfolders
- [store/](store/AGENTS.md) - feature and property store implementations
