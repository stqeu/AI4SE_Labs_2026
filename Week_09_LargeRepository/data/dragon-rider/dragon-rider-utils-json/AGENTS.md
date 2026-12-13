# dragon-rider-utils-json

## Purpose
JSON (Jackson) marshalling/unmarshalling helpers for dragon-rider domain objects
(`Feature`, `Property`, `Event`, `ToggleDoctrine`) and JSON-string mappers used by stores
that persist entities as JSON text.

## Main packages
- `org.dragonrider.utils.json` - static parsers + preconfigured Jackson `ObjectMapper`. See [src/main/java/org/dragonrider/utils/json/](src/main/java/org/dragonrider/utils/json/AGENTS.md)
- `org.dragonrider.utils.mapping` - `FeatureMapper`/`PropertyMapper`/`EventMapper<String>` implementations. See [src/main/java/org/dragonrider/utils/mapping/](src/main/java/org/dragonrider/utils/mapping/AGENTS.md)

## Key classes
- `FeatureJsonParser` : JSON -> `Feature`, `Feature[]`, permissions set, `ToggleDoctrine`; `featureArrayToJson`.
- `PropertyJsonParser` : JSON / Map -> `Property<?>` and `Property<?>[]`.
- `EventJsonParser` : JSON -> `Event` / `Event[]`; `eventArrayToJson`.
- `DragonRiderCustomObjectMapper` : base holder of a lenient Jackson `ObjectMapper` (single quotes, unquoted field names, ignores unknown properties, date format `dd/MM/yyyy`).
- `JsonStringFeatureMapper`, `JsonStringPropertyMapper`, `JsonStringEventMapper` : `toStore` = `bean.toJson()`, `fromStore` = matching parser.

## Entry points
Library only: no servlets, Spring config or stores. Parsers are static utility methods;
invalid JSON raises `IllegalArgumentException`.

## Configuration / resources
- `src/test/resources/test-dragon-rider-parser.xml` - test feature/property dataset.
- No main resources.

## Dependencies (pom.xml)
- dragon-rider-core (compile), jackson-databind
- dragon-rider-test (test scope), junit

## Used by
store-council-seal, dragon-hoard, goblin-vault, knot-weaver, phoenix-nest, raven-roost,
sorceress-chronicle, titan-hold-phoenix-vault, titan-vault, store-spring-sky-charter,
dragon-rider-webapi, dragon-rider-webapi-gryphon-codex.

## Subfolders
- [src/](src/AGENTS.md)
