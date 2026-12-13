# dragon-rider-store-guild-charter

Bridge between DragonRider properties and Apache Commons Configuration 1.x ("guild charter",
`org.apache.commons.configuration`). Works both ways: a commons `Configuration` as a DragonRider `PropertyStore`,
and a DragonRider `PropertyStore` as a commons `Configuration`.

## Main packages
- `org.dragonrider.commonsconf` - `PropertyStoreGuildCharter`, `DragonCharter`.

## Key classes / entry points
- `PropertyStoreGuildCharter` : extends core `AbstractPropertyStore`, backed by a commons `Configuration`.
- `DragonCharter` : extends commons `AbstractConfiguration`, backed by a DragonRider `PropertyStore`.

## Configuration and resources
- No main resources. Test resources: `application.properties`, `dragon-rider-configuration.xml`, `dragon-rider-properties.xml`.

## Dependencies (pom.xml)
- dragon-rider: `dragon-rider-core`, `dragon-rider-test` (test).
- External: `commons-configuration`; test: junit, logback, spring-test.

## Used by
- `dragon-rider-store-ember-ledger` (`PropertyStoreEmberLedger` extends `PropertyStoreGuildCharter`, uses `DragonCharter`).

## Subfolders
- [src/](src/AGENTS.md)
