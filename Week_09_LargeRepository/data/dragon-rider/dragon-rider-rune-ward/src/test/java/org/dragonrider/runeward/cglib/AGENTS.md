# dragon-rider-rune-ward/src/test/java/org/dragonrider/runeward/cglib

- `FeatureAdvisorCGLIBTest` : same scenarios as FeatureAdvisorTest, intended for the `cglib` profile (class-based proxies).
- `Aspect` : `@Component` AspectJ aspect; pass-through `@Around("execution(* org.dragonrider..*.*(..))")` (`aroundRestService`).
- `AspectConfiguration` : `@Configuration @Profile("cglib") @EnableAspectJAutoProxy(proxyTargetClass = true)`.
