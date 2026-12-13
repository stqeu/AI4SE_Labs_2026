# dragon-rider-store-spring-sky-charter/src/main/java/org/dragonrider/spring/skycharter/store

- `DragonRiderPropertyStoreSpringConfig` : extends `AbstractPropertyStore`, wraps a `PropertySource<Property<?>>`;
  `existProperty`, `readProperty`, `readAllProperties`, `listPropertyNames` (only for enumerable sources);
  `createProperty`, `deleteProperty`, `clear` throw `UnsupportedOperationException` (read-only).
- `DragonRiderEnvironmentRepository` : implements Spring Cloud Config `EnvironmentRepository`; `findOne` is a stub returning null.

No subfolders.
