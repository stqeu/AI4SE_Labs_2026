# dragon-rider-webapi/src/main/java/org/dragonrider/web/api

Package `org.dragonrider.web.api`: REST API implementation root (JAX-RS).

## Files
- `DragonRiderJacksonMapper` : `@Provider` `ContextResolver<ObjectMapper>` extending `DragonRiderCustomObjectMapper`
  (utils-json); `getContext()` returns the preconfigured mapper.
- `DragonRiderSwaggerConfiguration` : static Swagger `BeanConfig` (title, description, resource package, license, scan);
  `getBeanConfig()`.
- `package-info.java` : package doc.

## Subfolders
- [resources/](resources/AGENTS.md) - REST resources and exception mapper
- [security/](security/AGENTS.md) - security context classes
