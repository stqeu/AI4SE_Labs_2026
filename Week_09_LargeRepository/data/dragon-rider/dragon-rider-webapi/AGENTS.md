# dragon-rider-webapi

## Purpose
JAX-RS (JSR-311) REST API definition for dragon-rider, independent of the JAX-RS runtime:
resource classes, API beans (JSON DTOs), exception mapping, Jackson provider, Swagger metadata and
a security-context model. A concrete runtime (Jersey 2) is provided by dragon-rider-webapi-gryphon-codex.

## Main packages
- `org.dragonrider.web.api` - `DragonRiderJacksonMapper`, `DragonRiderSwaggerConfiguration`
- `org.dragonrider.web.api.resources` - REST resources + `RuntimeExceptionMapper`
- `org.dragonrider.web.api.resources.domain` - `*ApiBean` DTOs
- `org.dragonrider.web.api.security` - `DragonRiderSecurityContext`, `DRAGONRIDERSecurityContextHolder`

## Entry points (REST resources, all extend `AbstractResource`)
- `/dragonrider` `DragonRiderResource` : status, security info, `check/{uid}` (GET/POST)
- `/dragonrider/store` `RelicVaultResource` : store info, features, groups, clear, createSchema, cache
- `/dragonrider/store/features/{uid}` `FeatureResource` : CRUD, enable/disable, grant/remove role, add/remove group
- `/dragonrider/store/groups/{groupName}` `GroupResource` : read, enable, disable
- `/dragonrider/propertyStore` `PropertyStoreResource`, `/dragonrider/propertyStore/properties/{name}` `PropertyResource`
- `/dragonrider/monitoring` `MonitoringResource` : event statistics (all / per feature)
Roles via `@RolesAllowed(ROLE_READ / ROLE_WRITE)` from `DragonRiderWebConstants` (core).
`@Provider`s: `RuntimeExceptionMapper`, `DragonRiderJacksonMapper`.

## Configuration / resources
No resources folder, no tests. Swagger `BeanConfig` built statically in `DragonRiderSwaggerConfiguration`
(resource package `org.dragonrider.web.api.resources`).

## Dependencies (pom.xml)
- dragon-rider-core, dragon-rider-utils-json
- jsr311-api, swagger-annotations, swagger-jaxrs, jackson-annotations, jsr250-api; junit (test)

## Used by
dragon-rider-webapi-gryphon-codex.

## Subfolders
- [src/](src/AGENTS.md)
