# dragon-rider-webapi-gryphon-codex/src/test/java/org/dragonrider/web/api/test/it

Integration tests (`*TestIT`) of the REST resources using Jersey Test Framework.

## Files
- `AbstractWebResourceTestIT` : extends `JerseyTest`; static `DragonRider(TEST_FEATURES_FILE)`, `AssertDragonRider`,
  `configure()` -> `SampleDragonRiderJersey2Application`; target helpers `resourceStore()`, `resourceFeatures()`, `resourceGroups()`; `toJson()`.
- `SecuredJersey2Application` : application with `ApiConfig` API keys "123"/"456" (roles ROLE_USER, ROLE_ADMIN).
- `SecuredDRAGONRIDERResourceTestIT` : security via API key using `SecuredJersey2Application`.
- `DRAGONRIDERResource2TestIT` : `/dragonrider` (status, check GET/POST).
- `RelicVaultResource2TestIT`, `FeaturesResource2TestIT`, `GroupResourceTestIT`, `GroupsResourceGetTestIT` : store, features, groups resources.
- 7 `FeatureResource2*TestIT` classes : FeatureResource GET, POST, DELETE, PUT create/update (Auth1/2, Group1/2).

## Subfolders
None.
