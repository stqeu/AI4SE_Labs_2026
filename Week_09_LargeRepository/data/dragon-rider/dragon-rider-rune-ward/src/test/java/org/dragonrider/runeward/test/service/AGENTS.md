# dragon-rider-rune-ward/src/test/java/org/dragonrider/runeward/test/service

- `FlippingServiceStereotype` / `FlippingRepositoryStereotype` : interfaces with type-level `@Flip(name="language-french")`.
- `FlippingServiceEnglish/French` : `@Service("whole.english.service"/"whole.french.service")`.
- `FlippingRepositoryEnglish/French` : `@Repository("whole.english.repo"/"whole.french.repo")`.
- `FlippingServiceTest`, `FlippingRepositoryTest` : SpringJUnit4 tests.
- `package-info.java` : package doc.
