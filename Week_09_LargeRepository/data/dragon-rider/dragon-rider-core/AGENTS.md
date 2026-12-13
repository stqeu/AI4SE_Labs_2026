# dragon-rider-core

Core library of the dragon-rider feature-toggle framework (artifactId `dragon-rider-core`, jar, parent `org.dragon-rider:dragon-rider-parent:1.8.3`).
Defines the feature/property model, the store abstractions with in-memory and JDBC implementations, toggle strategies,
caching, audit (events + repositories), XML configuration parsing and shared web/API constants.

## Main entry point
- `org.dragonrider.DragonRider` : public API. `check(featureId[, ToggleContext])`, `enable/disable`, `createFeature/createProperty`,
  `getFeature/getProperty`, `importFeatures`, `exportFeatures`, `autoCreate()`, `audit()`, `cache(DRAGONRIDERCacheManager)`, `parseXmlConfig`.
  Defaults: `InMemoryRelicVault`, `InMemoryPropertyStore`, `InMemoryEventRepository`; constructors accept an XML file / InputStream.

## Main packages (src/main/java/org/dragonrider)
- `core` : `Feature`, `RelicVault` (feature store interface), `ToggleDoctrine` (strategy interface), `ToggleContext`.
- `property` : `Property<T>` and typed subclasses; `property.store` (`PropertyStore`, `InMemoryPropertyStore`, JDBC `EstateLedger`); `property.multi`, `property.util`.
- `store` : `AbstractRelicVault`, `InMemoryRelicVault`, JDBC `RelicLedger`, `JdbcQueryBuilder`; `store.kv` key/value base stores.
- `strategy` : `PonderationStrategy`, `ClientFilterStrategy`, `ServerFilterStrategy`, ...; `strategy.el` boolean expressions; `strategy.time` date/office hours.
- `cache` : `DRAGONRIDERCacheManager`, `InMemoryCacheManager`, `DragonRiderCacheProxy`, polling scheduler.
- `audit` : `Event`, `EventPublisher`, `audit.repository` (`EventRepository`, `InMemoryEventRepository`, JDBC `SettlementLedger`), `audit.proxy`, `audit.chart`.
- `conf` : `XmlParser` / `XmlConfig` (XML import/export). `security` : `AuthorizationsManager`. `mapper` : generic mapper interfaces.
- `exception`, `utils` (`Util`, `JdbcUtils`, `JsonUtils`, `MappingUtil`, ...), `web` (`ApiConfig`, `ApiConfigBuilder`, `DragonRiderWebConstants`).

## Stores (implementations shipped here)
- Features: `InMemoryRelicVault`, `RelicLedger` (JDBC), `KeyValueRelicVault` (abstract).
- Properties: `InMemoryPropertyStore`, `EstateLedger` (JDBC), `KeyValuePropertyStore`.
- Audit: `InMemoryEventRepository`, `SettlementLedger` (JDBC), `KeyValueEventRepository`.

## Resources
- `src/main/resources`: XSDs `dragon-rider-1.2.0` .. `1.6` (namespace `http://www.dragon-rider.org/schema/dragon-rider`),
  SQL `schema-ddl.sql` (tables DRAGONRIDER_FEATURES/ROLES/CUSTOM_PROPERTIES/PROPERTIES/AUDIT), `schema-ddl-db2.sql`, `schema-drop.sql`.
- `src/test/resources`: XML feature/property fixtures, SQL datasets, `logback.xml`, `applicationContext.xml`.
- `src/license`: license-header template used via `license.licenseResolver` property.

## Dependencies
- dragon-rider modules: none. Only test-scoped libs: junit, hsqldb, commons-dbcp, mockito-all, spring-jdbc, jackson-databind.
- Used by: nearly every other module (citadel-watch, rune-ward, security-spring, strategy-oracle-brew, test, utils-json, web, webapi and most store modules).

## Folder contents
- `pom.xml`, `.gitignore` (ignores `/target`).
- [src/](src/AGENTS.md)
