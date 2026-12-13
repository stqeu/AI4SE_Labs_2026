# dragon-rider-store-rune-coffer/src/main/java/org/dragonrider/cache

- `DragonRiderRuneCofferManager` : implements `DRAGONRIDERCacheManager` with JCache. Constructors `()`,
  `(CachingProvider)`, `(String providerClassName)`; `initCachingProvider`, `createCacheForFeatures`,
  `createCacheForProperties`, `getFeatureCacheConfiguration`/`getPropertyCacheConfiguration` (`MutableConfiguration`),
  `putFeature`, `getFeature`, `evictFeature`, `clearFeatures`, same for properties, `listCached*Names`,
  `getFeaturesCache`, `getPropertiesCache`, `getCacheManager`. Cache names `dragonriderFeatures`, `dragonriderProperties`.
- `package-info.java` : package javadoc.

No subfolders.
