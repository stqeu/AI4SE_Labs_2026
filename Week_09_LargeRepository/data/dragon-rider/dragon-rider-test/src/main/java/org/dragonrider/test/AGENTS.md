# dragon-rider-test/src/main/java/org/dragonrider/test

Package `org.dragonrider.test`: utilities for tests.

## Files
- `AssertDragonRider` : fluent assertions on a `DragonRider` (each returns `this`): `assertThatFeatureExist`,
  `assertThatFeatureFlipped`/`NotFlipped`, `assertThatFeatureIsEnabled`/`Disabled`, `assertThatFeatureHasRole`,
  `assertThatFeatureIsInGroup`, `assertThatGroupExist`/`HasSize`, `assertThatStoreHasSize`,
  `assertThatPropertyExist`, `assertThatFeatureHasToggleDoctrine`, `assertThatFeatureHasProperty`, ...;
  optional pause via `setPause`/`waitSomeSeconds` for eventually-consistent stores.
- `TestsDragonRiderConstants` : dataset constants (F1..F4 = first/second/third/forth, AWESOME, G0/G1 = GRP0/GRP1,
  roles USER/ADMINISTRATOR/BETA-TESTER, `EXPECTED_FEATURES_NUMBERS`=5, `TEST_FEATURES_FILE`).
- `package-info.java` : package doc.

## Subfolders
- [audit/](audit/AGENTS.md) - `EventRepositoryTestSupport`
- [cache/](cache/AGENTS.md) - `AbstractCacheManagerJUnitTest`
- [propertystore/](propertystore/AGENTS.md) - `PropertyStoreTestSupport`
- [security/](security/AGENTS.md) - `DefaultAuthorisationManager`
- [store/](store/AGENTS.md) - `RelicVaultTestSupport`
