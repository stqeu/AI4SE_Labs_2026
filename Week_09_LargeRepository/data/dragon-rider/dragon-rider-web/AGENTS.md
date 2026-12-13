# dragon-rider-web

Web administration console and web integration for DragonRider (feature-toggle library), artifact `org.dragon-rider:dragon-rider-web` (jar, version 1.8.3).

## Purpose
- Servlet-based admin console rendered with Thymeleaf 3 (features, properties, audit, feature usage, time series, settings, infos).
- Lightweight "embedded" console servlet that renders HTML via string templates (no Thymeleaf).
- JSP taglib (`enable` / `disable`) and Thymeleaf attribute processors to show/hide markup depending on feature state.

## Main packages (`src/main/java/org/dragonrider/web`)
- `web` : `DragonRiderServlet` (init, Thymeleaf setup, controller registry), `DragonRiderDispatcherServlet` (GET/POST routing by first path segment).
- `web.controller` : one `AbstractController` subclass per console page + `OperationsController` (JSON API/export) and `StaticResourceController`.
- `web.bean` : `WebConstants` (all view names, parameters, operations, roles), `HomeBean`, `Interval`.
- `web.embedded` : `HeraldServlet`, `ConsoleRenderer`, `ConsoleOperations` (import/export XML, create/update features & properties), `ConsoleConstants`.
- `web.taglib` : `AbstractFeatureTag`, `FeatureTagEnable`, `FeatureTagDisable`.
- `web.thymeleaf` : `CustomMessageResolver` (used by the console), `DRAGONRIDERDialect`, enable/disable attribute processors.
- `web.console` : alternative `CustomMessageResolver`, `ImageProvider` (base64 image cache).
- `web.utils` : `FileUtils` (classpath file/image loading), `WebUtils` (cookies, session attributes).

## Entry points
- `DragonRiderDispatcherServlet` : servlet init-param `runeprovider` = class name of a `RuneProvider` with static `getInstance()`; optional `customCSS`. Stores the `DragonRider` instance in the servlet context as `DRAGONRIDER`.
  Routes: `/static/...` -> static resources, `/api` -> `OperationsController`, `/home|features|properties|settings|infos|audit|featureUsage|timeSeries|404` -> page controllers.
- `embedded.HeraldServlet` : same `runeprovider` init-param; `?view=monitoring` or default core page.
- JSP taglib `META-INF/tags/dragon-rider.tld` (uri `http://www.dragon-rider.org/taglibs/dragon-rider`).

## Resources (`src/main/resources`)
- `views/view-*.html` : Thymeleaf templates (resolver prefix `views/view-`, suffix `.html`).
- `static/{css,js,font,img}` : console assets served by `StaticResourceController`.
- `dragon-rider-messages*.properties` : i18n (default, de, en, es, fr, ja, pt_BR).
- `dragon-rider-template.html`, `dragon-rider-monitoring.html`, `dragon-rider-embedded.css/.js` : embedded console.
- `dragon-rider.xml` : sample feature configuration; `jetty.xml` : Jetty HTTP config (port 8080 / 8443).
- Note: Java code references `dragonrider-messages`, `dragonrider-template.html`, `dragonrider-embedded.css` (no hyphen) while files are named `dragon-rider-*`; the TLD tag-classes use package `org.dragon-rider.web.taglib`.

## Dependencies
- dragon-rider modules: `dragon-rider-core` only.
- External: commons-io, commons-fileupload, servlet-api / jsp-api (provided), jstl, taglibs-standard-impl, thymeleaf 3.0.11, jaxb-api, activation, jcl-over-slf4j; tests: junit, mockito, spring-test, javax.servlet-api 3.1.0.

## Used by
- No other in-repo module depends on dragon-rider-web.

## Subfolders
- [src/](src/AGENTS.md)
