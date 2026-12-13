# dragon-rider-store-dragon-hoard/src/main/java/org/dragonrider/dragonhoard

Package `org.dragonrider.dragonhoard`: connectivity and Ektorp repository views.

## Files
- `DragonHoardConnection` : fluent builder (`url`, `dbName`, `host`, `port`, `userName`, `password`, `enableSsl`,
  `maxConnections`, `connectionTimeout`, `createDatabaseIfNotExists`, `featureType`/`propertyType`/`eventType`).
  `initClient()` builds `StdHttpClient` -> `StdDragonHoardInstance` -> `StdDragonHoardConnector` (from URL or host/port);
  `getDragonHoardConnector()`, `disconnect()`.
- `DragonHoardConstants` : `DEFAULT_FEATURE_TYPE`/`PROPERTY_TYPE`/`EVENT_TYPE` (`dragonrider_*`), `DEFAULT_DBNAME`
  (`dragonrider`), `DEFAULT_DATABASE_PORT` 5984, `SSL_PORT` 443, http/https protocol names.
- `DragonHoardFeatureView` : `DragonHoardRepositorySupport<DragonHoardFeature>` with `@View("all")` map filtering on feature type.
- `DragonHoardPropertyView` : same for `DragonHoardProperty`.
- `DragonHoardEventView` : same for `DragonHoardEvent`.

## Subfolders
- [document/](document/AGENTS.md) : document beans.
- [store/](store/AGENTS.md) : RelicVault / PropertyStore / EventRepository implementations.
