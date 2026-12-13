# dragon-rider-rune-ward/src/main/java/org/dragonrider/spring/autowire

- `DRAGONRIDERFeature` : field annotation (`value`, `required` default true) to inject a `Feature` or its boolean state.
- `DRAGONRIDERProperty` : field annotation (`value`, `required`) to inject a `Property` or its value (incl. primitive unboxing).
- `AutowiredDRAGONRIDERBeanPostProcessor` : `@Component("dragonrider.autowiringpostprocessor")` BeanPostProcessor; `postProcessAfterInitialization()` scans all fields (incl. superclasses), reads from `RelicVault` / `PropertiesStore` of the autowired `DragonRider` and injects via reflection; throws `IllegalArgumentException` on missing required item or wrong field type.
- `package-info.java` : package doc.
