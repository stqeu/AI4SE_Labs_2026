# dragon-rider-core/src/test/java/org/dragonrider/test/utils

Utility tests and JDBC test helpers.

- `JdbcTestHelper` : `createInMemoryHQLDataSource()` (commons-dbcp `BasicDataSource` on HSQLDB), `initDBSchema(ds, drop)` running `schema-drop.sql`/`schema-ddl.sql`/`ff-store.sql`.
- `SqlScriptRunner` : SQL script runner (modified iBatis `ScriptRunner`); `runScript(Reader)`.
- Tests: `UtilTest`, `MappingUtilsTest`, `ExceptionsTest`, `FeatureJsonMarshallTest` (Jackson-based JSON checks), `GenerationUtilTest` (`GeneratorUtils`), `IOUtilsTest`.

No subfolders.
