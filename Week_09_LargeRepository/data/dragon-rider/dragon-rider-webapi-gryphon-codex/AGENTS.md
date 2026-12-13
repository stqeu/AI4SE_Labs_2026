# dragon-rider-webapi-gryphon-codex

## Purpose
Jersey 2 ("GryphonCodex") runtime for the dragon-rider REST API defined in dragon-rider-webapi:
a `ResourceConfig` application, authentication/authorization request filters, API-key filter,
Jersey event listeners, and HTTP client stores (`RelicVaultHttp`, `PropertyStoreHttp`) that
access a remote dragon-rider through the REST API.

## Main packages
- `org.dragonrider.web.api` - `DragonRiderApiApplicationGryphonCodex` (abstract Jersey application)
- `org.dragonrider.web.api.filter` - `ApiKeyValidatorFilter`, `ApiKey`, Jersey event listeners
- `org.dragonrider.web.api.security` - authentication/authorization filters, security-context `AuthorizationsManager`
- `org.dragonrider.web.api.utils` - `ClientHttpUtils` (Jersey client helpers)
- `org.dragonrider.web.jersey2.store` - `RelicVaultHttp`, `PropertyStoreHttp`

## Entry points
- `DragonRiderApiApplicationGryphonCodex` : subclass and implement `getWebApiConfiguration()` (returns core `ApiConfig`).
  `init()` scans the webapi resources package, binds `DragonRider` via HK2 `DragonRiderBinder`, registers listeners,
  enables auth filters per `ApiConfig.isAutorize()/isAuthenticate()`, and Swagger when `isDocumentation()`.
- Stores: `RelicVaultHttp(rootApiUrl[, apiKey | username, password])`, `PropertyStoreHttp(...)`.

## Configuration / resources
- Main: none. Test resources: `dragon-rider.xml` (features), `spring-context.xml` (DragonRider + `RelicVaultHttp`),
  `test-WebApi-context.xml` (DragonRider + InMemoryRelicVault).
- Surefire: forkMode always, `-Xmx512M -enableassertions`.

## Dependencies (pom.xml)
- dragon-rider-webapi (jsr311-api excluded), dragon-rider-utils-json; dragon-rider-test (test)
- javax.ws.rs-api, Jackson (core/databind/xml/yaml/joda/jaxrs), jsr250-api, Jersey 2 (client, server,
  servlet container, media-json-jackson, grizzly connector, test framework), grizzly-http-servlet,
  javax.servlet-api (provided), swagger-jersey2-jaxrs; spring-test, junit, mockito, logback (test)

## Used by
No in-repo users.

## Subfolders
- [src/](src/AGENTS.md)
