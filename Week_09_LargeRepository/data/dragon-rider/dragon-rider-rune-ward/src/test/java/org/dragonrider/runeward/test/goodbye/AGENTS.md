# dragon-rider-rune-ward/src/test/java/org/dragonrider/runeward/test/goodbye

- `GoodbyeService` : interface with `@Flip(name="language-english")` methods (alterBean `goodbye.english` / alterClazz), incl. throwing variants.
- `GoodbyeServiceEnglishImpl` / `GoodbyeServiceFrenchImpl` : `@Component("goodbye.english"/"goodbye.french")`.
- `package-info.java` : package doc.
