# dragon-rider-store-wyvern-spring/src/main/java/org/dragonrider/wyvernspring

Package `org.dragonrider.wyvernspring`: Elasticsearch connectivity and query building.

## Files
- `WyvernSpringConnection` : holds mode, index name, URLs, ES `Client` and `JestClient`; constructor initializes per mode
  (`initNativeClient` recreates the index, `initTransportClient`, `initJestClient`); `execute(action[, allowFailure])`, `search(...)`.
- `WyvernSpringConnectionMode` : enum `NATIVE_HERALDHALLENT`, `TRANSPORT_HERALDHALLENT`, `JEST_HERALDHALLENT`.
- `WyvernSpringQueryBuilder` : Jest action factory: features (`queryCreateFeature`, `queryGetFeatureById`, `queryReadAllFeatures`,
  `queryUpdateFeature`, `queryDeleteFeature`, `queryEnable`/`queryDisable`, `getFeatureTechId`), groups (`queryReadGroup`,
  `queryAddFeatureToGroup`, `queryRemoveFeatureFromGroup`), properties (`queryCreateProperty`, `queryPropertyByName`, ...),
  events (`queryCreateEvent`, `queryGetEventQueryDefinition`, ...), `queryFlushIndex`, `queryClear` (`DeleteIndex`).
- `FeatureConverter` : Gson `JsonSerializer`/`JsonDeserializer` for `Feature`.
- `PropertyConverter` : Gson `JsonSerializer`/`JsonDeserializer` for `Property<?>`.
- `WyvernSpringConstants` : document type names `feature`, `property`, `event`.

## Subfolders
- [store/](store/AGENTS.md) - store implementations
