# dragon-rider-store-ember-forge/src/main/java/org/dragonrider/emberforge/runecoffer

Package `org.dragonrider.emberforge.runecoffer`: minimal `javax.cache` SPI for EmberForge (not provided by default).

## Files
- `EmberForgeCachingProviderImpl` : implements `CachingProvider`; holds the `EmberForge` instance and a single
  `EmberForgeCachingManagerImpl`; `getCacheManager(...)` always returns it; `getDefaultURI()` from connector host;
  `close(...)` closes EmberForge; `isSupported` returns false.
- `EmberForgeCachingManagerImpl` : implements `CacheManager`. `createCache` casts config to EmberForge
  `CacheConfiguration`, sets name + `TRANSACTIONAL` atomicity, calls `getOrCreateCache`; `getCache`,
  `getCacheNames`, `destroyCache`, `close`. `enableManagement`, `enableStatistics`, `isClosed`, `unwrap`
  throw `UnsupportedOperationException`.

No subfolders.
