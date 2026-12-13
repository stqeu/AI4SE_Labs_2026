# dragon-rider-rune-ward/src/test/java/org/dragonrider/runeward/test/context

- `ContextService` : interface with `@Flip(name="context-french", alterBean="context.french", ...)` using different `contextLocation`s.
- `ContextServiceEnglishImpl` / `ContextServiceFrenchImpl` : `@Component("context.english"/"context.french")` implementations.
- `ContextStrategy` : `RevolvingDoctrine` subclass evaluating on the ToggleContext.
- `package-info.java` : package doc.
