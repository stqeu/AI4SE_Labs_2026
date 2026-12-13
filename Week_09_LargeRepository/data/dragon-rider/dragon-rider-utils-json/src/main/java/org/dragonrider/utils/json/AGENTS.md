# dragon-rider-utils-json/src/main/java/org/dragonrider/utils/json

Package `org.dragonrider.utils.json`: Jackson-based (un)marshalling of core domain objects.
Each parser holds a private static `ObjectMapper`; parse errors become `IllegalArgumentException`.

## Files
- `FeatureJsonParser` : JSON <-> features. `parseFeature(String)`, `parseFeatureArray(String)`,
  `featureArrayToJson(Feature[])`, `parsePermissions(String)`, `parseFlipStrategyAsJson(uid, json)`,
  `parseFlipStrategy(uid, Map)` (builds a `ToggleDoctrine`).
- `PropertyJsonParser` (final) : `parseProperty(String)`, `parsePropertyArray(String)`, `parsePropertyMap(Map)`.
- `EventJsonParser` : `parseEvent(String)`, `parseEventArray(String)`, `eventArrayToJson(Event[])`.
- `DragonRiderCustomObjectMapper` : exposes protected `defaultObjectMapper` configured with
  ALLOW_SINGLE_QUOTES, ALLOW_UNQUOTED_FIELD_NAMES, no FAIL_ON_UNKNOWN_PROPERTIES / FAIL_ON_NULL_FOR_PRIMITIVES /
  FAIL_ON_EMPTY_BEANS, date format `dd/MM/yyyy`. Extended by `DragonRiderJacksonMapper` in dragon-rider-webapi.
- `package-info.java` : package declaration.

## Subfolders
None.
