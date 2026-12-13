# dragon-rider-store-ember-ledger

Integration of DragonRider properties with Netflix Archaius ("ember ledger", `com.netflix.config`, artifact
`archaius-core`). Lets a DragonRider `PropertyStore` act as an Archaius polled configuration source, and exposes an
Archaius/commons-configuration `AbstractConfiguration` as a DragonRider `PropertyStore`.

## Main packages
- `org.dragonrider.emberledger` - `DragonRiderPolledConfigurationSource`, `PropertyStoreEmberLedger`.

## Key classes / entry points
- `DragonRiderPolledConfigurationSource` : implements Archaius `PolledConfigurationSource`; `poll()` returns a full
  `PollResult` of all store properties as strings.
- `PropertyStoreEmberLedger` : extends `PropertyStoreGuildCharter` (from store-guild-charter); installs the given
  configuration in Archaius `ConfigurationManager` if none is installed; can wrap a `PropertyStore` via `DragonCharter`.

## Configuration and resources
- No main resources. Test resources (identical to store-guild-charter): `application.properties`,
  `dragon-rider-configuration.xml`, `dragon-rider-properties.xml`.

## Dependencies (pom.xml)
- dragon-rider: `dragon-rider-store-guild-charter`, `dragon-rider-test` (test).
- External: `archaius-core`, `spring-core`, `spring-context`; test: junit, logback, spring-test.

## Used by
- No other in-repo module depends on it.

## Subfolders
- [src/](src/AGENTS.md)
