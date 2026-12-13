# dragon-rider-webapi/src/main/java/org/dragonrider/web/api/security

Package `org.dragonrider.web.api.security`: security model for the REST API.

## Files
- `DragonRiderSecurityContext` : `javax.ws.rs.core.SecurityContext` + `Serializable`; user name, auth scheme
  (API key or BASIC), set of user roles; `isUserInRole`, `getUserRoles`.
- `DRAGONRIDERSecurityContextHolder` : `ThreadLocal` holder; `save(SecurityContext)`, `getSecurityContext()`.
- `package-info.java` : package doc.

## Subfolders
None.
