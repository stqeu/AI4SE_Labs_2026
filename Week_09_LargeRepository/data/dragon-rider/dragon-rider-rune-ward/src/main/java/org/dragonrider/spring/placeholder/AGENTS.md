# dragon-rider-rune-ward/src/main/java/org/dragonrider/spring/placeholder

- `DragonRiderPropertiesPlaceHolderConfigurer` : `BeanFactoryPostProcessor` (Ordered, BeanNameAware); `postProcessBeanFactory()` visits every other bean definition with the visitor below.
- `PropertiesPlaceHolderBeanDefinitionVisitor` : `BeanDefinitionVisitor`; `parseStringValue()` replaces `@dragonriderProperty{name}` with property value and `@dragonriderFeature{uid}` with feature enable state; detects circular references, throws `PropertyNotFoundException` / `FeatureNotFoundException`.
- `package-info.java` : package doc.
