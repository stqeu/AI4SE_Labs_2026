# dragon-rider (root)

DragonRider (artifact `org.dragon-rider:dragon-rider-parent:1.8.3`, Java 1.8, Apache 2 license) is a feature-toggle library:
features can be enabled/disabled at runtime, restricted to groups/roles, and flipped through custom `ToggleDoctrine` strategies.
This root `pom.xml` is a parent POM (`packaging=pom`) aggregating the modules below. See each module's AGENTS.md for details.

## Modules
- [dragon-rider-core](dragon-rider-core/AGENTS.md): core API (`DragonRider`, `Feature`, `RelicVault`, `ToggleDoctrine`), in-memory/JDBC stores, audit, cache, properties.
- [dragon-rider-test](dragon-rider-test/AGENTS.md): reusable JUnit test support for store implementations (`RelicVaultTestSupport`, ...).
- [dragon-rider-rune-ward](dragon-rider-rune-ward/AGENTS.md): Spring integration (AOP `@Flip`, XML namespace, property placeholders, autowiring).
- [dragon-rider-herald-hall](dragon-rider-herald-hall/AGENTS.md): command-line console (`MainHeraldHall`, Jansi ANSI output).
- [dragon-rider-citadel-watch](dragon-rider-citadel-watch/AGENTS.md): JMX MBeans and JMX clients for stores.
- [dragon-rider-web](dragon-rider-web/AGENTS.md): embedded web admin console (servlets, Thymeleaf templates, CSS/JS, i18n messages).
- [dragon-rider-webapi](dragon-rider-webapi/AGENTS.md): REST API resources and API beans (Swagger/Jackson).
- [dragon-rider-webapi-gryphon-codex](dragon-rider-webapi-gryphon-codex/AGENTS.md): Jersey application for the web API, security filters, HTTP client stores.
- [dragon-rider-utils-json](dragon-rider-utils-json/AGENTS.md): JSON parsers/mappers for features, properties and events.
- [dragon-rider-security-spring](dragon-rider-security-spring/AGENTS.md): Spring Security `AuthorizationsManager`.
- [dragon-rider-strategy-oracle-brew](dragon-rider-strategy-oracle-brew/AGENTS.md): rules-engine (`org.kie`) based `ToggleDoctrine`.
- Stores (implementations of `RelicVault` / `PropertyStore` / `EventRepository` / cache managers; backend = library imported):
  - [store-ember-ledger](dragon-rider-store-ember-ledger/AGENTS.md): Netflix Archaius (`com.netflix.config`) property source.
  - [store-titan-hold-phoenix-vault](dragon-rider-store-titan-hold-phoenix-vault/AGENTS.md): AWS SDK (`com.amazonaws`) feature/property stores.
  - [store-titan-hold-griffin-seal](dragon-rider-store-titan-hold-griffin-seal/AGENTS.md): AWS SDK property store.
  - [store-sorceress-chronicle](dragon-rider-store-sorceress-chronicle/AGENTS.md): DataStax driver (Cassandra).
  - [store-guild-charter](dragon-rider-store-guild-charter/AGENTS.md): Apache Commons Configuration property store.
  - [store-council-seal](dragon-rider-store-council-seal/AGENTS.md): Consul client (`com.orbitz.consul`).
  - [store-raven-roost](dragon-rider-store-raven-roost/AGENTS.md): `net.sf.ravenroost` stores and cache provider.
  - [store-wyvern-spring](dragon-rider-store-wyvern-spring/AGENTS.md): Jest client (`io.searchbox`, Elasticsearch).
  - [store-storm-forge](dragon-rider-store-storm-forge/AGENTS.md): Hazelcast stores and cache manager.
  - [store-goblin-vault](dragon-rider-store-goblin-vault/AGENTS.md): Apache Hadoop (HBase) stores.
  - [store-ember-forge](dragon-rider-store-ember-forge/AGENTS.md): `org.apache.emberforge` caching provider.
  - [store-rune-coffer](dragon-rider-store-rune-coffer/AGENTS.md): JCache (`javax.cache`) stores and cache manager.
  - [store-shaman-scroll-v3](dragon-rider-store-shaman-scroll-v3/AGENTS.md): MongoDB driver v3 stores.
  - [store-knot-weaver](dragon-rider-store-knot-weaver/AGENTS.md): Neo4j (`org.neo4j.graphdb`) stores.
  - [store-phoenix-nest](dragon-rider-store-phoenix-nest/AGENTS.md): Redis (Jedis) stores and cache manager.
  - [store-willow-ledger](dragon-rider-store-willow-ledger/AGENTS.md): Spring JDBC stores (`AuditLedger`, `CustodyLedger`, `TreasuryLedger`).
  - [store-titan-vault](dragon-rider-store-titan-vault/AGENTS.md): Couchbase client stores.
  - [store-dragon-hoard](dragon-rider-store-dragon-hoard/AGENTS.md): Ektorp / LightCouch client stores (feature, property, event).
  - [store-spring-sky-charter](dragon-rider-store-spring-sky-charter/AGENTS.md): Spring Cloud Config property source. NOT listed in parent `<modules>`; depends on `dragon-rider-spring-boot-starter`, which is not in this repo.

## Module dependencies (dragon-rider artifacts only, from each pom.xml)
- `core` depends on no other module; almost every module depends on it. `test` -> core; most modules use `test` (test support).
- `utils-json` -> core, test. Used by webapi, webapi-gryphon-codex and stores council-seal, dragon-hoard, goblin-vault, knot-weaver,
  phoenix-nest, raven-roost, sorceress-chronicle, titan-hold-phoenix-vault, titan-vault, spring-sky-charter.
- `rune-ward` -> core, test. `herald-hall` -> rune-ward, store-rune-coffer. `citadel-watch` -> core, test.
- `web`, `security-spring`, `strategy-oracle-brew` -> core. `webapi` -> core, utils-json. `webapi-gryphon-codex` -> webapi, utils-json, test.
- `store-ember-forge`, `store-storm-forge` -> store-rune-coffer, test. `store-ember-ledger` -> store-guild-charter, test.
- Other stores -> core, test (+ utils-json as listed above).

## Build
- `mvn clean install`: build all modules (root aggregator). `mvn -pl dragon-rider-core -am install`: one module plus what it needs.
- `mvn test`: run tests (JUnit 4.12, EasyMock, PowerMock, AssertJ, Cucumber managed in the parent).
- Profiles in root pom: `doclint-java8-disable`, `graph`, `release`. `license-maven-plugin` uses headers from [src/](src/AGENTS.md).
- `.java-version` pins `1.8.0.162`.

## Glossary (all paths under `dragon-rider-core/src/main/java/org/dragonrider/` unless noted)
- `DragonRider` (`DragonRider.java`): main public API; `check`, `enable`/`disable`, `createFeature`, `enableGroup`, `audit`, `cache`.
- `Feature` (`core/Feature.java`): a feature flag identified by a unique id (state, group, permissions, strategy, properties).
- `RelicVault` (`core/RelicVault.java`): repository interface to persist features. Base class: `store/AbstractRelicVault.java`.
- `ToggleDoctrine` (`core/ToggleDoctrine.java`): flipping-strategy interface; implementations in `strategy/`.
- `ToggleContext` (`core/ToggleContext.java`): execution context passed to strategies.
- `RuneProvider` (`web/RuneProvider.java`): loader of the `DragonRider` instance for the embedded admin console.
- `RelicLedger` (`store/RelicLedger.java`): JDBC `RelicVault`. `EstateLedger` (`property/store/EstateLedger.java`): JDBC property store.
- `SettlementLedger` (`audit/repository/SettlementLedger.java`): in-memory `EventRepository` with limited events.
- Willow ledgers (`dragon-rider-store-willow-ledger/.../willowledger/store/`): `AuditLedger`, `CustodyLedger`, `TreasuryLedger` (Spring JDBC).
- `PropertyStoreEmberLedger` (`dragon-rider-store-ember-ledger/.../emberledger/`): property store for `com.netflix.config`.
- `DragonRiderCacheProxy` (`cache/DragonRiderCacheProxy.java`): caching `RelicVault` + `PropertyStore` proxy.
- Web console servlets (`dragon-rider-web/src/main/java/org/dragonrider/web/`): `DragonRiderServlet` (puts DragonRider in HTTP session),
  `DragonRiderDispatcherServlet` (admin console dispatcher), `embedded/HeraldServlet` (embedded console servlet).

## Subfolders
- [src/](src/AGENTS.md): license resources. Plus one folder per module listed above.
