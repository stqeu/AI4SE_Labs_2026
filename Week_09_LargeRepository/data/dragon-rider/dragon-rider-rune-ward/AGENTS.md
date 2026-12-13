# dragon-rider-rune-ward

Spring/AOP integration for DragonRider: annotation-driven feature flipping (`@Flip`), field autowiring of
features/properties, a custom Spring XML namespace (`<dragonrider:...>`) and a `@dragonriderProperty{}` placeholder configurer.

## Main packages (src/main/java)
- `org.dragonrider.runeward` : `Flip` annotation, `FeatureAdvisor` (AOP MethodInterceptor), `FeatureAutoProxy` (auto proxy creator), `ContextLocation`.
- `org.dragonrider.spring.autowire` : `@DRAGONRIDERFeature` / `@DRAGONRIDERProperty` + `AutowiredDRAGONRIDERBeanPostProcessor`.
- `org.dragonrider.spring.namespace` : `DragonRiderNameSpaceHandler` + bean definition parsers for the XML tags.
- `org.dragonrider.spring.placeholder` : `DragonRiderPropertiesPlaceHolderConfigurer` + `PropertiesPlaceHolderBeanDefinitionVisitor`.

## Entry points
- Spring beans (component-scan): `ff.advisor` (FeatureAdvisor), `ff.autoproxy` (FeatureAutoProxy), `dragonrider.autowiringpostprocessor`.
- XML namespace `http://www.dragon-rider.org/schema/springns`, registered via `META-INF/spring.handlers` / `spring.schemas`, schema `springns-tags-1.4.xsd`.

## Configuration and resources
- `src/main/resources/springns-tags-1.4.xsd`, `META-INF/spring.handlers`, `META-INF/spring.schemas`.
- Test Spring contexts and a test feature file in `src/test/resources`.
- `.gitignore` ignores `/target/`.

## Dependencies
- dragon-rider: `dragon-rider-core` (compile), `dragon-rider-test` (test).
- Other: slf4j-api, spring-context; test: spring-test, spring-aspects.

## Used by
- `dragon-rider-herald-hall`.

## Subfolders
- [src/](src/AGENTS.md)
