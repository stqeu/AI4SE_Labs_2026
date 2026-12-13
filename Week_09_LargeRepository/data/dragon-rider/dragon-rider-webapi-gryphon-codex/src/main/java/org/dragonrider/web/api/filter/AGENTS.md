# dragon-rider-webapi-gryphon-codex/src/main/java/org/dragonrider/web/api/filter

Package `org.dragonrider.web.api.filter`.

## Files
- `ApiKeyValidatorFilter` : `ContainerRequestFilter`; rejects (401 `WebApplicationException`) requests without the
  API-key header, with an unknown key, or with an expired key. Keys in static map (`get/setValidApiKeysMap`).
- `ApiKey` : POJO (userId, value, expirationTime) used by the filter.
- `JerseyApplicationEventListener` : `@Provider` `ApplicationEventListener`; logs application events, returns a
  `JerseyRequestEventListener` from `onRequest`.
- `JerseyRequestEventListener` : `@Provider` `RequestEventListener`; logs per-request events.

## Subfolders
None.
