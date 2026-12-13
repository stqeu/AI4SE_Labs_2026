# dragon-rider-store-spring-sky-charter

## Purpose
Bridge between dragon-rider properties and Spring Cloud Config ("SkyCharter"): exposes the dragon-rider property
store as a Spring `PropertySource` at bootstrap, and offers a read-only dragon-rider `PropertyStore` backed by a
Spring `PropertySource`. NOT listed in the parent pom `<modules>`, so it is not built with the reactor.

## Main packages (src/main/java/org/dragonrider/spring/skycharter)
- `source` : `DragonRiderBootstrapConfiguration`, `DragonRiderPropertySourceLocator`, `DragonRiderPropertySource`.
- `store` : `DragonRiderPropertyStoreSpringConfig`, `DragonRiderEnvironmentRepository` (stub).

## Key classes
- `DragonRiderBootstrapConfiguration` : `@Configuration`; nested config (active unless
  `spring.cloud.custom.config.enabled=false`) gets the `DragonRider` bean injected and declares a
  `DragonRiderPropertySourceLocator` bean.
- `DragonRiderPropertySourceLocator` : `PropertySourceLocator.locate()` returns a `DragonRiderPropertySource`.
- `DragonRiderPropertySource` : `EnumerablePropertySource` named "DRAGONRIDERSource" reading the dragon-rider property store.
- `DragonRiderPropertyStoreSpringConfig` : `AbstractPropertyStore` reading from a Spring `PropertySource`; writes throw
  `UnsupportedOperationException`.
- `DragonRiderEnvironmentRepository` : Spring Cloud Config `EnvironmentRepository`; `findOne` returns null (TODO).

## Entry points
- `src/main/resources/META-INF/spring.factories` registers a `BootstrapConfiguration`. Note: it references
  `org.dragon-rider.spring.sky-charter.source.DragonRiderBootstrapConfiguration`, which does not match the actual
  package `org.dragonrider.spring.skycharter.source`.

## Configuration and resources
- `application.properties` (empty), `spring.factories`. `.springBeans` : Eclipse Spring IDE project descriptor (no configs).
- No test sources.

## Dependencies (from pom.xml)
- `dragon-rider-spring-boot-starter` (not in this repo), `dragon-rider-utils-json`, `dragon-rider-test` (test).
  External: `spring-cloud-config-server`, `commons-logging`; test: `spring-test`, junit, logback.

## Used by
No other in-repo module depends on it.

## Subfolders
- [src/](src/AGENTS.md)
