# dragon-rider-webapi-gryphon-codex/src/main/java/org/dragonrider/web/api/security

Package `org.dragonrider.web.api.security`.

## Files
- `DragonRiderAuthenticationFilter` : `ContainerRequestFilter`; reads the `Authorization` header, accepts API key
  (checked against `ApiConfig.getApiKeys()`) or HTTP BASIC (checked against `ApiConfig.getUsers()`), then sets a
  `DragonRiderSecurityContext` with permissions from `ApiConfig.getPermissions()`; WADL GETs bypass; else 401.
  Static `get/setApiConfig`.
- `DragonRiderAuthorizationFilter` : `ContainerRequestFilter`; evaluates JSR-250 `@DenyAll` (403), `@PermitAll`,
  `@RolesAllowed` on the matched resource (`ResourceInfo`) against the user roles in `DragonRiderSecurityContext`.
- `DRAGONRIDERSecurityContextAuthenticationManager` : `AbstractAuthorizationManager` returning current user name and
  permissions from `DRAGONRIDERSecurityContextHolder`.

## Subfolders
None.
