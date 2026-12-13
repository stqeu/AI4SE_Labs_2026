# dragon-rider-core/src/main/java/org/dragonrider/property

Typed configuration properties (key/value with optional fixed allowed values).

## Key files
- `Property<T>` : abstract base (name, description, type, value, fixedValues, readOnly); abstract `fromString(String)`;
  `asString/asInt/asDouble/asBoolean`, `setValueFromString`, `add2FixedValue`, `toJson()`.
- `EstateScroll` : default `Property<String>` (simple string property).
- `BasePropertyBean` : plain bean (name, description, type, value as String, fixedValues), parent of `util.PropertyJsonBean`.
- `PropertyLogLevel` : `Property<LogLevel>` with nested enum `LogLevel` (TRACE..FATAL) and `trace()/debug()/info()/warn()/error()/fatal()` setters.

## Typed subclasses (each: constructors + `fromString`)
- Numbers: `PropertyInt`, `PropertyLong`, `PropertyShort`, `PropertyByte`, `PropertyDouble`, `PropertyFloat`, `PropertyBigDecimal`, `PropertyBigInteger`.
- Others: `PropertyBoolean`, `PropertyClass` (`Class<?>`), `PropertyDate`, `PropertyCalendar`, `PropertyInstant` (with `ZoneOffset`), `PropertyLocalDateTime`.
- `package-info.java`.

## Subfolders
- [multi/](multi/AGENTS.md) : list/set/map multi-valued properties.
- [store/](store/AGENTS.md) : PropertyStore interface and implementations.
- [util/](util/AGENTS.md) : property factory and JSON bean.
