# dragon-rider-utils-json/src/main/java/org/dragonrider/utils/mapping

Package `org.dragonrider.utils.mapping`: mappers converting domain beans to/from JSON strings
(used by stores persisting JSON text).

## Files
- `JsonStringFeatureMapper` : implements `FeatureMapper<String>`; `toStore(Feature)` -> `toJson()`, `fromStore(String)` -> `FeatureJsonParser.parseFeature`.
- `JsonStringPropertyMapper` : implements `PropertyMapper<String>`; `toStore(Property<?>)` -> `toJson()`, `fromStore(String)` -> `PropertyJsonParser.parseProperty`.
- `JsonStringEventMapper` : implements `EventMapper<String>`; `toStore(Event)` -> `toJson()`, `fromStore(String)` -> `EventJsonParser.parseEvent`.

## Subfolders
None.
