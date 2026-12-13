# dragon-rider-store-goblin-vault/src/main/java/org/dragonrider/goblinvault/mapper

Package `org.dragonrider.goblinvault.mapper`: implementations of core mapper interfaces with `Put` as store type.

## Files
- `GoblinVaultFeatureMapper` : `FeatureMapper<Put>`; `toStore(Feature)` writes uid, description, enable, group, roles
  (JSON), strategy, custom properties; `fromStore(Result)` rebuilds the `Feature`.
- `GoblinVaultPropertyMapper` : `PropertyMapper<Put>`; `toStore(Property)` writes name, type, value, description, fixed
  values into CF `p`; `fromStore(Result)`.
- `GoblinVaultEventMapper` : `EventMapper<Put>`; `toStore(Event)` writes uuid, source, name, action, type, duration,
  host, user, value, date (`yyyyMMdd`), timestamp, custom keys into CF `evt`; `fromStore(Result)`.

No subfolders.
