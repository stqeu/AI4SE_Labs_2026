# dragon-rider-store-phoenix-nest/src/main/java/org/dragonrider/cache

- `DragonRiderCacheManagerPhoenixNest` : implements `DRAGONRIDERCacheManager` on Redis. `putFeature`/`putProperty`
  store `toJson()` under `DRAGONRIDER_FEATURE_<uid>` / `DRAGONRIDER_PROPERTY_<name>` with `expire(timeToLive)`
  (default `DEFAULT_TTL`); `getFeature`/`getProperty` parse via `FeatureJsonParser`/`PropertyJsonParser`;
  `evictFeature`, `evictProperty`, `clearFeatures` (SCAN + DEL), `clearProperties`, `listCachedFeatureNames`,
  `listCachedPropertyNames`. Constructors: default, `(host, port)`, `(PhoenixNestConnection)`.
- `package-info.java` : package javadoc.

No subfolders.
