# dragon-rider-web/src/main/java/org/dragonrider/web/embedded

Standalone, Thymeleaf-free console: HTML is built by string replacement on classpath templates.

## Files
- `HeraldServlet` : `HttpServlet`; `init` loads the `RuneProvider` from init-param `runeprovider`; `doGet` renders `pageCore` (default) or `pageMonitoring` (`?view=monitoring`), handling GET feature/property operations (`workWithFeature`, `workWithProperties`); `doPost` handles XML upload and ops edit/create feature, edit/create property, toggle group.
- `ConsoleRenderer` : static rendering helpers: `renderPage`, `renderPageMonitoring`, `renderResources` (css/js), `renderMessageBox`, `msg`/`renderMsgProperty`/`renderMsgGroup`, private row renderers for features, properties, audit, groups and permissions.
- `ConsoleOperations` : static operations on `DragonRider`: `createFeature`, `updateFeatureDescription`, `createProperty`, `updateProperty`, `importFile` (XML via `XmlParser`, create-or-update features and properties), `exportFile` (XML download). Also used by `controller.HomeController` / `OperationsController`.
- `ConsoleConstants` : ~60 constants (params, operations, `TEMPLATE_FILE`="dragonrider-template.html", `TEMPLATE_FILE_MONITORING`, `RESOURCE_CSS_FILE`, `RESOURCE_JS_FILE`, `PROVIDER_PARAM_NAME`="runeprovider").
- `package-info.java` : license header only.

## Subfolders
- None.
