# dragon-rider-web/src/main/resources

Classpath resources of the web console.

## Files
- `dragon-rider-messages.properties` + `_de`, `_en`, `_es`, `_fr`, `_ja`, `_pt_BR` : console i18n messages (~170-207 keys each). Note: resolvers in Java look for `dragonrider-messages*.properties` (no hyphen).
- `dragon-rider-template.html` : HTML skeleton of the embedded console (`HeraldServlet`, logo inlined as base64).
- `dragon-rider-monitoring.html` : embedded console monitoring page template.
- `dragon-rider-embedded.css`, `dragon-rider-embedded.js` : inline CSS/JS for the embedded console (JS bundles bootstrap button/modal code plus console functions).
- `dragon-rider.xml` : sample DragonRider XML config (schema `dragon-rider-1.4.0.xsd`) with features (e.g. `dragon-rider.consoleAdmin.authenticated`, `AwesomeFeature`, `f1`..) and properties.
- `jetty.xml` : Jetty `HttpConfiguration` (port `jetty.port` default 8080, secure port 8443, buffer/header sizes).

## Subfolders
- [META-INF/](META-INF/AGENTS.md) : JSP tag library descriptor.
- [static/](static/AGENTS.md) : CSS, JS, fonts, images served under `/static/...`.
- [views/](views/AGENTS.md) : Thymeleaf templates of the admin console.
