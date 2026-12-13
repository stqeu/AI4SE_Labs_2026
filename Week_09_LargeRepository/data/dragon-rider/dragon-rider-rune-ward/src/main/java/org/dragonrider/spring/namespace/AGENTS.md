# dragon-rider-rune-ward/src/main/java/org/dragonrider/spring/namespace

Custom Spring XML namespace.

- `DragonRiderNameSpaceHandler` : `NamespaceHandlerSupport`; registers parsers for tags `dragonrider` and `property-placeholder`.
- `DragonRiderBeanDefinitionParser` : builds a `DragonRider` bean; attribute `fileName` -> `InMemoryRelicVault` + `InMemoryPropertyStore`, `authManager` -> bean reference for `authorizationsManager`.
- `DRAGONRIDERPlaceHolderBeanDefinitionParser` : registers a `DragonRiderPropertiesPlaceHolderConfigurer` bean (`dragonrider.placeholder`) referencing bean `dragonrider`, order 2.
- `DragonRiderNameSpaceConstants` : tag/attribute names (`fileName`, `autocreate`, `authManager`, `storeProperty`, `storeFeature`, `auditRepository`) and bean ids.
- `package-info.java` : package doc.
