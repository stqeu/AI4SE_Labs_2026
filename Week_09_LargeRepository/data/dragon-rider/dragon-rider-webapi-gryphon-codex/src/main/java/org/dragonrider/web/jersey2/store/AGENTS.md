# dragon-rider-webapi-gryphon-codex/src/main/java/org/dragonrider/web/jersey2/store

Package `org.dragonrider.web.jersey2.store`: stores that delegate to a remote dragon-rider REST API via Jersey client.

## Files
- `RelicVaultHttp` : extends `AbstractRelicVault`; constructors `(rootApiUrl)`, `(rootApiUrl, apiKey)`,
  `(rootApiUrl, username, password)`. Implements read/readAll/exist/create/update/delete, enable/disable,
  grant/remove role, group operations, clear, createSchema over HTTP.
- `PropertyStoreHttp` : extends `AbstractPropertyStore`; same constructor variants; exist/create/read/delete,
  readAll, listPropertyNames, clear, createSchema over HTTP.

## Subfolders
None.
