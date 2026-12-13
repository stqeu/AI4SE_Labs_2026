# dragon-rider-store-raven-roost/src/main/java/org/dragonrider/ravenroost

- `DragonRiderRavenRoostWrapper` : lazily creates Ehcache `CacheManager` (from `Configuration`, classpath XML, or default)
  and caches `dragonriderCacheFeatures` / `dragonriderCacheProperties`; `getCacheFeatures()`, `getCacheProperties()`.
  Throws `IllegalArgumentException` if the XML resource is missing.
- `DRAGONRIDERRavenRoostConstants` : `DEFAULT_TIME_TO_LIVE`, `DEFAULT_TIME_TO_IDLE` (120), cache names.
- `package-info.java` : package javadoc.

No subfolders.
