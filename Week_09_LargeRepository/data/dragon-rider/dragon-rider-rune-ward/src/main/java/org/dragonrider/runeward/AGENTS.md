# dragon-rider-rune-ward/src/main/java/org/dragonrider/runeward

AOP-based feature flipping of Spring beans.

- `Flip` : runtime annotation (method or type, @Inherited); attributes `name`, `toggledoctrine`, `flippingInitParams`, `contextLocation`, `alterClazz`, `alterBean`.
- `FeatureAdvisor` : `@Component("ff.advisor")` MethodInterceptor; `invoke()` finds `@Flip` on method/interface/impl, `check()` evaluates the feature via `DragonRider.check` or `checkOveridingStrategy`, then calls `invokeAlterBean()` or `invokeAlterClazz()`; returns null if feature off and no alternative.
- `FeatureAutoProxy` : `@Component("ff.autoproxy")` `AbstractAutoProxyCreator`; proxies beans whose (non `java.*`) interfaces carry `@Flip` on the type or a method; caches results per interface.
- `ContextLocation` : enum `NONE`, `PARAMETER` (ToggleContext taken from method args), `DRAGONRIDER` (from `getCurrentContext()`).
- `package-info.java` : package doc.
