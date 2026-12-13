# dragon-rider-rune-ward/src/test/java/org/dragonrider/runeward/test/noannotation

Beans declared in `applicationContext-no-annotation.xml` (no stereotype annotations).

- `GreetingService2` : interface with `@Flip` for `language-french` / `language-german`.
- `GreetingServiceEnglishImpl2`, `GreetingServiceFrenchImpl2`, `GreetingServiceGermanImpl` : implementations.
- `RuneWardWithoutAnnotationTest` : SpringJUnit4 test (alterBean, alterClazz).
