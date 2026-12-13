# dragon-rider-core/src/test/java/org/dragonrider/test

Top-level tests of the `DragonRider` API plus shared test support.

## Support classes
- `TestConstantsDragonRider` : interface with the shared dataset constants (features `first`, `second`, `third`, `forth`, groups `GRP0`, `GRP1`, expected counts).
- `AbstractDragonRiderTest` : base class building a `DragonRider` per test (abstract `initDragonRider()`) with `AssertDragonRider` helper.
- `AssertDragonRider` : fluent assertions (`assertThatFeatureExist`, `assertThatFeatureFlipped`, `assertThatPropertyExist`, `assertThatCurrentUserIsAllowedOnFeature`, ...).
- `DefinedPermissionSecurityManager` : test `AuthorizationsManager` with fixed user/permissions.

## Tests
- `DragonRiderTest` (33 tests) : main API (check, enable/disable, groups, autocreate, import/export, properties).
- `DragonRiderInitializationTest` : constructor/initialization paths (with Mockito).
- `DragonRider_autocreate_multithreaded_Test` : concurrent autocreate on `check`.
- `FeatureTest` : `Feature` bean, JSON, permissions, custom properties.

## Subfolders
- [audit/](audit/AGENTS.md) : event, publisher, audit proxy and event repository tests.
- [cache/](cache/AGENTS.md) : cache manager and cache proxy tests.
- [parser/](parser/AGENTS.md) : XML parser tests.
- [property/](property/AGENTS.md) : property types and property store tests.
- [security/](security/AGENTS.md) : authorization tests.
- [store/](store/AGENTS.md) : feature store tests (in-memory, JDBC).
- [strategy/](strategy/AGENTS.md) : toggle strategy tests.
- [utils/](utils/AGENTS.md) : utility tests and JDBC test helpers.
- [web/](web/AGENTS.md) : ApiConfig tests.
