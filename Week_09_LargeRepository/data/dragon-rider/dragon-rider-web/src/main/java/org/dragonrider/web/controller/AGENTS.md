# dragon-rider-web/src/main/java/org/dragonrider/web/controller

Controllers of the Thymeleaf admin console. Each page controller is registered by `DragonRiderServlet` under its view name and rendered as template `views/view-<view>.html`.

## Base types
- `AbstractController` : holds `DragonRider`, `TemplateEngine`, `successView`; `get(req,res)` / `post(req,res)` build a `WebContext` (uptime, version, security user/permissions, locale from `lang` param/session/cookie), call abstract `get/post(req,res,ctx)`, put errors in `msgType`/`msgInfo`, then process the template. Helpers `parseQuery` / `buildQuery` build `EventQueryDefinition` from request dates.
- `AdminConsoleController` : interface (`process`, `getTemplateFile`); no implementations in this module.

## Page controllers (view name)
- `HomeController` (`home`) : GET shows `HomeBean`; POST handles multipart XML import (`ConsoleOperations.importFile`), `OP_CREATE_SCHEMA` (`createSchema()`), `OP_CLEAR_CACHE` (clears cache proxy features/properties).
- `FeaturesController` (`features`) : GET ops enable/disable, add/remove/clear permissions, remove custom property; POST edit/create/delete/rename/copy feature and toggle group; builds feature list, strategies, groups.
- `PropertiesController` (`properties`) : POST create/delete/edit/rename/copy property; GET add/delete fixed values; lists properties.
- `AuditController` (`audit`) : audit trail from `EventRepository.getAuditTrail` for a time interval.
- `FeatureUsageController` (`featureUsage`), `TimeSeriesController` (`timeSeries`) : set date window (`from`/`to`, `fromJS`/`toJS`) for graph pages.
- `SettingsController` (`settings`) : GET toggles audit (`audit(true/false)`).
- `InfosController` (`infos`), `NotFoundController` (`404`) : static pages.

## Non-page controllers
- `OperationsController` (route `api`) : GET returns JSON or file: `OP_EXPORT` (XML export via `ConsoleOperations.exportFile`), features, properties, feature-usage hit-count graphs, time series, audit events.
- `StaticResourceController` (route `static/{css|js|font|img}/{file}`) : serves classpath `static/` resources via `FileUtils`, cached in maps; 404 otherwise.

## Subfolders
- None.
