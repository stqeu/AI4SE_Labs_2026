# dragon-rider-web/src/main/java/org/dragonrider/web/thymeleaf

Thymeleaf 3 integration.

## Files
- `CustomMessageResolver` : `IMessageResolver` registered by `DragonRiderServlet`; loads `dragonrider-messages.properties` (default) and `dragonrider-messages_<lang>.properties` from the classpath, caches per language; `resolveMessage`, `createAbsentMessageRepresentation`.
- `DRAGONRIDERDialect` : empty `AbstractDialect` subclass (name passed to constructor); registers no processors.
- `DragonRiderEnableAttrProcessor` : `AbstractStandardConditionalVisibilityTagProcessor`; `isVisible` returns `new DragonRider().check(feature)` for the attribute value (false if empty).
- `DragonRiderDisableAttrProcessor` : same as above but returns `!check(feature)` (visible when feature is off; false if empty).

## Subfolders
- None.
