# dragon-rider-rune-ward/src/test/java/org/dragonrider/runeward/test/greeting

- `GreetingService` : interface, `@Flip(name="language-french")` via alterBean `greeting.french` / alterClazz.
- `GreetingServiceEnglishImpl` / `GreetingServiceFrenchImpl` : `@Component("greeting.english"/"greeting.french")`.
- `GreetingServiceTest` : SpringJUnit4 test; flipping, with parameter context and thread-local context.
- `package-info.java` : package doc.
