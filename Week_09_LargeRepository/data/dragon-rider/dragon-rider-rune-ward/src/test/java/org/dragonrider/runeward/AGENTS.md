# dragon-rider-rune-ward/src/test/java/org/dragonrider/runeward

- `FeatureAdvisorTest` : SpringJUnit4 test (`applicationContext-dragonrider-runeward-test.xml`); flipping with `alterBean` / `alterClazz`, exception propagation.
- `FeatureAdvisorBisTest` : checks `IllegalArgumentException` for an invalid flipped service.

## Subfolders
- [cglib/](cglib/AGENTS.md) : same scenarios with CGLIB/AspectJ proxies.
- [tag/](tag/AGENTS.md) : XML namespace tag tests.
- [test/](test/AGENTS.md) : sample services and scenario tests.
