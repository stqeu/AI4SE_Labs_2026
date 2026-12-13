# dragon-rider-test

## Purpose
Shared test-support library: abstract JUnit "contract" test suites that every store/cache/event
repository implementation extends, fluent assertions on a `DragonRider` instance, a test
`AuthorizationsManager`, the shared test dataset and constants. Classes live in `src/main`
so other modules consume it as a (usually test-scoped) dependency.

## Main packages
- `org.dragonrider.test` - `AssertDragonRider`, `TestsDragonRiderConstants`
- `org.dragonrider.test.store` - `RelicVaultTestSupport` (feature store contract)
- `org.dragonrider.test.propertystore` - `PropertyStoreTestSupport`
- `org.dragonrider.test.audit` - `EventRepositoryTestSupport`
- `org.dragonrider.test.cache` - `AbstractCacheManagerJUnitTest`
- `org.dragonrider.test.security` - `DefaultAuthorisationManager`

## How it is used
Implementations subclass a `*TestSupport` and implement the factory method:
`initStore()` (RelicVault), `initPropertyStore()`, `initRepository()` (EventRepository),
`getCacheManager()`. All test logic is inherited.

## Configuration / resources (src/main/resources)
- `test-dragon-rider-features.xml` - shared dataset (features first, second, third, forth, AwesomeFeature; groups GRP0, GRP1; properties).
- `logback.xml`, `logback-test.xml` - console logging config.
- Note: code references the file name `test-dragonrider-features.xml` (`TestsDragonRiderConstants.TEST_FEATURES_FILE`), which differs from the resource file name above.

## Dependencies (pom.xml)
- dragon-rider-core; jcl-over-slf4j, logback-classic, junit (compile)
- hsqldb, mockito-all, spring-jdbc (test)

## Used by
Most modules, typically test scope: citadel-watch, rune-ward, utils-json, webapi-gryphon-codex,
all store modules (store-*, dragon-hoard, goblin-vault, knot-weaver, phoenix-nest, raven-roost,
sorceress-chronicle, titan-*, willow-ledger, wyvern-spring, shaman-scroll-v3, rune-coffer, ...).

## Other files
- `.gitignore` : ignores `/bin`.

## Subfolders
- [src/](src/AGENTS.md)
