# dragon-rider-webapi/src/main/java/org/dragonrider/web/api/resources

Package `org.dragonrider.web.api.resources`: JAX-RS resources (Swagger-annotated, JSON).

## Files
- `AbstractResource` : base class; `@Context` injection of `DragonRider`, `UriInfo`, `Request`, `SecurityContext`;
  `getRelicVault()`, `getPropertyStore()`, `getRepo()` (EventRepository).
- `DragonRiderResource` : `@Path("/dragonrider")`; `getStatus()` -> `DragonRiderStatusApiBean`, `getSecurityStatus()`,
  `check` (GET `check/{uid}`) and `checkPOST` (form params -> `ToggleContext`, 400 on invalid params); both save the security context in `DRAGONRIDERSecurityContextHolder`.
- `RelicVaultResource` : `@Path("/dragonrider/store")`; `get()`, `readFeatures()`, `readGroups()`, `clearFeatures()`,
  `createSchema()`, cache `getStatus()` / `clear()`.
- `FeatureResource` : `@Path("/dragonrider/store/features/{uid}")`; `read`, `upsertFeature` (PUT), `deleteFeature`,
  `operationEnable`/`Disable`, `operationGrantRole`/`RemoveRole`, `operationAddGroup`/`RemoveGroup`.
- `GroupResource` : `@Path("/dragonrider/store/groups/{groupName}")`; `read`, `operationEnable`, `operationDisableGroup`.
- `PropertyStoreResource` : `@Path("/dragonrider/propertyStore")`; `get()`, `readProperties()`, `clearProperties()`,
  `createSchema()`, cache status/clear.
- `PropertyResource` : `@Path("/dragonrider/propertyStore/properties/{name}")`; `read`, `upsertProperty`, `deleteProperty`, `operationUpdate`.
- `MonitoringResource` : `@Path("/dragonrider/monitoring")`; `getMonitoringStatus(start, end)`, `getFeatureMonitoring(uid, ...)`.
- `RuntimeExceptionMapper` : `@Provider`; maps not-found -> 404, already-exist -> 409, access exceptions -> 503,
  `WebApplicationException` -> its status, else 500.
- `package-info.java` : package doc.

## Subfolders
- [domain/](domain/AGENTS.md) - API beans (DTOs)
