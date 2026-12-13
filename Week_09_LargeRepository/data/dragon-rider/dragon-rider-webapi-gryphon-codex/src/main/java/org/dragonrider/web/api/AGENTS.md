# dragon-rider-webapi-gryphon-codex/src/main/java/org/dragonrider/web/api

Package `org.dragonrider.web.api` (same package as in dragon-rider-webapi): Jersey 2 REST API implementation.

## Files
- `DragonRiderApiApplicationGryphonCodex` : abstract Jersey `ResourceConfig`. Abstract `getWebApiConfiguration()`
  -> `ApiConfig`. `init()` registers resources from `DragonRiderResource`'s package, inner HK2 `DragonRiderBinder`
  (binds `ApiConfig.getDragonRider()` to `DragonRider`), `JerseyApplicationEventListener`, `JerseyRequestEventListener`;
  registers `DragonRiderAuthenticationFilter` and/or `DragonRiderAuthorizationFilter` per `ApiConfig`;
  configures Swagger `BeanConfig` (host, port, base path `/<webContext>/api`) when documentation is enabled.
- `package-info.java` : package doc.

## Subfolders
- [filter/](filter/AGENTS.md) - API key filter and Jersey event listeners
- [security/](security/AGENTS.md) - authentication/authorization filters
- [utils/](utils/AGENTS.md) - Jersey client helpers
