# dragon-rider-core/src/main/java/org/dragonrider/utils

Static helper classes (no third-party dependencies).

- `Util` : assertions (`assertNotNull`, `assertHasLength`, `assertParamHasLength`, `assertEvent`, ...), collection helpers (`set`, `list`, `join`, `asCollection`), color gradients for charts (`getColorsGradient`), `instanciatePrivate`, map key lookup.
- `JdbcUtils` : `isTableExist`, `executeUpdate`, `buildStatement`, close/rollback helpers for connections, statements, result sets.
- `JsonUtils` : hand-written JSON serialization (`valueAsJson`, `collectionAsJson`, `mapAsJson`, `permissionsAsJson`, `toggledoctrineAsJson`, `customPropertiesAsJson`, `cacheJson`).
- `MappingUtil` : property type name mapping (`mapPropertyType`, `mapSimpleType`), param string <-> map (`fromMap`, `toMap`), `instanceToggleDoctrine` (reflective strategy creation, optional custom `ClassLoader`).
- `GeneratorUtils` : generates Java interface source with feature/property name constants (`generateInterfaceConstantsSource`, `generateInterfaceConstantFile`).
- `IOUtil` : `resolveHostName()` via `InetAddress` (toggle `setUseInetAddress`).
- `TimeUtils` : `getTodayMidnightTime`, `getTomorrowMidnightTime`.
- `OptionalEx` : `ifPresent(Optional, Consumer).orElse(Runnable)` helper.
- `package-info.java`.

No subfolders.
