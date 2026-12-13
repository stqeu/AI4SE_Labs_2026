# dragon-rider-store-shaman-scroll-v3

## Purpose
MongoDB implementation of dragon-rider stores for the Mongo Java driver 3.x API (`MongoClient`, `MongoDatabase`,
`MongoCollection<Document>`). "ShamanScroll" is the project's name for MongoDB. Provides a feature store,
property store and a minimal event repository.

## Main packages (src/main/java/org/dragonrider/mongo)
- `mongo` : `ShamanScrollConstants` (default db/collection names and document field names).
- `mongo.mapper` : Feature/Property/Event <-> `org.bson.Document` mappers and fluent document builders.
- `mongo.store` : `RelicVaultMongo`, `PropertyStoreMongo`, `EventRepositoryMongo`.

## Key classes
- `RelicVaultMongo` : features in collection `dragonrider_feature` (db `dragonrider`), `_id` = feature uid; CRUD,
  roles, groups via `$set` updates; `createSchema()` creates the collection if missing.
- `PropertyStoreMongo` : properties in `dragonrider_property`.
- `EventRepositoryMongo` : `saveEvent` inserts into `dragonrider_event`; query/hit-count methods return empty results.
- `MongoFeatureMapper`, `MongoPropertyMapper`, `MongoEventMapper` : conversions; `FeatureDocumentBuilder`,
  `PropertyDocumentBuilder` : build filter/update documents.

## Entry points
Store constructors taking `MongoClient` (+ db/collection name), `MongoDatabase` or `MongoCollection<Document>`
(optionally with an XML features file to import). No Spring config or servlets.

## Configuration and resources
- No main resources. Test resource `dragon-rider.xml` (sample features). Tests use Fongo (in-memory Mongo).
- `mongo-java-driver` 3.2.2 is `provided` scope (version not fixed for users). `.gitignore` ignores `/bin`.

## Dependencies (dragon-rider modules, from pom.xml)
- `dragon-rider-core`, `dragon-rider-test` (test). External: `mongo-java-driver` (provided); test: `fongo`, `spring-test`.

## Used by
No other in-repo module depends on it.

## Subfolders
- [src/](src/AGENTS.md)
