# dragon-rider-store-council-seal/src/main/java/org/dragonrider/councilseal

Package `org.dragonrider.councilseal`: connectivity to Consul.

## Files
- `CouncilSealConnection` : implements `KeyValueDriver<String,String>` on a `com.orbitz.consul.Consul` client.
  Constructors: default (`Consul.builder().build()`) or with a `Consul` (null rejected). Lazily exposes
  `getAgentClient()`, `getHealthClient()`, `getKeyValueClient()`. Key ops: `existKey`, `getValue`
  (throws `IllegalArgumentException` if missing), `putValue`, `deleteKey`. Dictionaries: `getFeatureList`,
  `registerFeature`, `unregisterFeature`, `getPropertyList`, `registerProperty`, `unregisterProperty`
  (comma-separated lists stored under `DRAGONRIDER/FEATURES_DICTIONARY` / `DRAGONRIDER/PROPERTIES_DICTIONARY`).
  Audit keys: `getHitCountKey`, `getMissKey`, `getAuditTrailKey` = prefix + `yyyyMMdd/name/uuid`.
- `CouncilSealConstants` : key prefixes `DRAGONRIDER`, `DRAGONRIDER/FEATURES/`, `/PROPERTIES/`, `/AUDIT/`, `/HITS/`, `/MISS/`.
- `package-info.java` : package javadoc.

## Subfolders
- [store/](store/AGENTS.md)
