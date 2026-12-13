# dragon-rider-web/src/main/java/org/dragonrider/web

Root package of the web console. Contains the two console servlets; everything else lives in subpackages.

## Files
- `DragonRiderServlet` : `HttpServlet`; `init(ServletConfig)` loads the `RuneProvider` named by init-param `runeprovider` (reflection, static `getInstance()`), puts the `DragonRider` in the servlet context (`DRAGONRIDER`, optional `customCSS`), builds the Thymeleaf `TemplateEngine` (`ClassLoaderTemplateResolver`, prefix `views/view-`, suffix `.html`, `thymeleaf.CustomMessageResolver`), creates `StaticResourceController`, `OperationsController` and registers page controllers in the static `mapOfControllers` keyed by view name.
- `DragonRiderDispatcherServlet` : extends `DragonRiderServlet`; `doGet`/`doPost` take the first path segment (default `home`) and dispatch to `staticResourceController` (`static`), `operationsController` (`api`) or the matching page controller; unknown views fall back to `404`.
- `package-info.java` : license header only.

## Subfolders
- [bean/](bean/AGENTS.md) : constants and view beans.
- [console/](console/AGENTS.md) : alternative message resolver, image cache.
- [controller/](controller/AGENTS.md) : Thymeleaf page controllers, JSON API, static resources.
- [embedded/](embedded/AGENTS.md) : standalone `HeraldServlet` console rendered from string templates.
- [taglib/](taglib/AGENTS.md) : JSP feature tags.
- [thymeleaf/](thymeleaf/AGENTS.md) : Thymeleaf message resolver, dialect, attribute processors.
- [utils/](utils/AGENTS.md) : file and servlet helpers.
