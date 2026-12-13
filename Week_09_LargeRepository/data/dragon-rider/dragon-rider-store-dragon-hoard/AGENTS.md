# dragon-rider-store-dragon-hoard

Store implementation persisting DragonRider features, properties and audit events as JSON documents in a
CouchDB-style document database ("dragon hoard", default port 5984), using the Ektorp library (`org.ektorp`).

## Main packages
- `org.dragonrider.dragonhoard` - `DragonHoardConnection` (fluent connection builder), `DragonHoardConstants`,
  Ektorp repository views `DragonHoardFeatureView`, `DragonHoardPropertyView`, `DragonHoardEventView`.
- `org.dragonrider.dragonhoard.document` - Lombok document beans `DragonHoardFeature`, `DragonHoardProperty`, `DragonHoardEvent`.
- `org.dragonrider.dragonhoard.store` - `RelicVaultDragonHoard`, `PropertyStoreDragonHoard`, `EventStoreDragonHoard`.

## Entry points (stores)
- `RelicVaultDragonHoard` (extends `AbstractRelicVault`), `PropertyStoreDragonHoard` (extends `AbstractPropertyStore`),
  `EventStoreDragonHoard` (extends `AbstractEventRepository`); each built from a `DragonHoardConnection` + matching view.
- Each document stores the entity as a JSON string (`toJson()` / utils-json parsers), discriminated by a `type`
  field (`dragonrider_feature`, `dragonrider_property`, `dragonrider_event`).
- `EventStoreDragonHoard` only implements `saveEvent`/`getEventByUUID`; hit counts, history, audit trail and purge return empty / no-op.

## Configuration and resources
- Defaults in `DragonHoardConstants` (db `dragonrider`, port 5984, SSL port 443). No main resources.
- `src/test/resources/dragon-rider.xml` : sample features/groups (no properties).

## Dependencies (pom.xml)
- dragon-rider: `dragon-rider-core`, `dragon-rider-utils-json`, `dragon-rider-test` (test).
- External: `lightcouch` 0.2.0, `org.ektorp` + `org.ektorp.spring` 1.5.0, `lombok`, `commons-codec`;
  test: spring-test, junit, mockito, logback, `testcontainers` 1.11.2.

## Used by
- No other in-repo module depends on it.

## Subfolders
- [src/](src/AGENTS.md)
