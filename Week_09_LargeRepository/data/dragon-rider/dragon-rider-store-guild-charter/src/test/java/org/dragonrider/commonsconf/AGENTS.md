# dragon-rider-store-guild-charter/src/test/java/org/dragonrider/commonsconf

## Files
- `DragonCharterTest` : large unit test (~500 lines) of `DragonCharter` over `InMemoryPropertyStore("dragonrider-configuration.xml")`:
  subset, getProperties, add/set/clear property, getKeys, typed getters, `InvalidPropertyTypeException` cases.
- `GuildCharterWithPropertyStoreTest` : uses `DragonCharter` inside a commons `CompositeConfiguration` and reads values.
- `PropertyStoreGuildCharterTest` : extends `PropertyStoreTestSupport` for `PropertyStoreGuildCharter(new PropertiesConfiguration("application.properties"))`;
  overrides some tests (e.g. `initializationKO` expects `IllegalStateException`).

No subfolders.
