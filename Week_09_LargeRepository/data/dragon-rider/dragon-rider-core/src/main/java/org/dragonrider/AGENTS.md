# dragon-rider-core/src/main/java/org/dragonrider

Root package of the core library.

## Files
- `DragonRider` : main public API (~1000 lines). Holds the `RelicVault` (default `InMemoryRelicVault`), `PropertyStore` (default `InMemoryPropertyStore`),
  `EventRepository` (default `InMemoryEventRepository`), optional `AuthorizationsManager` and `EventPublisher`.
  Key methods: `check(featureId[, ToggleContext])` (evaluates enable flag, permissions and the feature's `ToggleDoctrine`, publishes check events when audit is on),
  `checkOveridingStrategy`, `enable/disable`, `enableGroup/disableGroup`, `createFeature`, `createProperty`, `getFeature`, `getProperty`,
  `importFeatures/importProperties`, `exportFeatures`, `delete`, `autoCreate()` (create missing features on check), `audit()` (wraps stores in audit proxies),
  `cache(DRAGONRIDERCacheManager)` (wraps stores in `DragonRiderCacheProxy`), `parseXmlConfig`, `getRelicVault`, `getPropertiesStore`, `getEventRepository`.
  Constructors: no-arg, `(String xmlFile)`, `(InputStream)`.
- `package-info.java` : package javadoc.

## Subfolders
- [audit/](audit/AGENTS.md) : events, publisher, audit proxies, repositories, charts.
- [cache/](cache/AGENTS.md) : cache manager and cache proxy.
- [conf/](conf/AGENTS.md) : XML configuration parser.
- [core/](core/AGENTS.md) : Feature, RelicVault, ToggleDoctrine, ToggleContext.
- [exception/](exception/AGENTS.md) : runtime exceptions.
- [mapper/](mapper/AGENTS.md) : generic mapper interfaces for store drivers.
- [property/](property/AGENTS.md) : typed properties and property stores.
- [security/](security/AGENTS.md) : authorization manager abstraction.
- [store/](store/AGENTS.md) : feature store implementations (in-memory, JDBC, key/value).
- [strategy/](strategy/AGENTS.md) : toggle strategies.
- [utils/](utils/AGENTS.md) : static helpers (JDBC, JSON, mapping, IO).
- [web/](web/AGENTS.md) : web/REST API configuration beans and constants.
