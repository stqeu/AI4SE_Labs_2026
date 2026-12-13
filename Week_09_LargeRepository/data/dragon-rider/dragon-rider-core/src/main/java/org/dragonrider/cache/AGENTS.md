# dragon-rider-core/src/main/java/org/dragonrider/cache

Cache layer in front of feature and property stores.

- `DRAGONRIDERCacheManager` : cache interface; `putFeature/getFeature/evictFeature/clearFeatures`, same for properties, `listCachedFeatureNames`, `getCacheProviderName`, native cache accessors.
- `InMemoryCacheManager` : map-based implementation with optional time-to-live (warns not to use with shared/clustered stores).
- `InMemoryCacheEntry<T>` : cached value with insertion date and TTL; `hasReachTimeToLive()`.
- `DragonRiderCacheProxy` : implements both `RelicVault` and `PropertyStore`; reads go through the cache, writes go to the target and evict; `startPolling(delay)`/`stopPolling()`.
- `Store2CachePollingScheduler` : scheduled executor that periodically runs the polling worker; `start(delay)`, `stop()`.
- `Store2CachePollingWorker` : `Runnable` reading all features/properties from target stores into the cache.
- `package-info.java`.

No subfolders.
