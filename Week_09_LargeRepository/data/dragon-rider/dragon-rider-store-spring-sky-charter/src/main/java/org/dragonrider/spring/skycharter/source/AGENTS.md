# dragon-rider-store-spring-sky-charter/src/main/java/org/dragonrider/spring/skycharter/source

- `DragonRiderBootstrapConfiguration` : `@Configuration` with nested `DragonRiderPropertySourceConfiguration`
  (`@EnableConfigurationProperties`, `@ConditionalOnProperty("spring.cloud.custom.config.enabled", matchIfMissing=true)`);
  constructor-injected `DragonRider`; `@Bean customPropertySourceLocator()`.
- `DragonRiderPropertySourceLocator` : implements `PropertySourceLocator`; `locate(Environment)` -> `DragonRiderPropertySource`.
- `DragonRiderPropertySource` : extends `EnumerablePropertySource<Map<String, Property<?>>>`, name "DRAGONRIDERSource";
  `getPropertyNames()` lists store names, `getProperty(name)` returns the `Property` or null.
- `package-info.java` : package javadoc.

No subfolders.
