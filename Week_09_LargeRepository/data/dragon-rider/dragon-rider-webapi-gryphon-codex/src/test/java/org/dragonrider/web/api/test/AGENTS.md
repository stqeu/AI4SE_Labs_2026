# dragon-rider-webapi-gryphon-codex/src/test/java/org/dragonrider/web/api/test

Package `org.dragonrider.web.api.test`: unit tests and sample application.

## Files
- `SampleDragonRiderJersey2Application` : test subclass of `DragonRiderApiApplicationGryphonCodex` wrapping a given `DragonRider` (host localhost).
- `JacksonMarshallingTest` : JSON marshalling tests.
- `ApiKeyBeanTest` : tests `ApiKey` POJO.
- `Base64EncodingTest` : Base64 encoding for BASIC auth.

## Subfolders
- [embedded/](embedded/AGENTS.md) - embedded Grizzly server integration test
- [filter/](filter/AGENTS.md) - filter unit tests (Mockito)
- [it/](it/AGENTS.md) - JerseyTest-based resource integration tests
