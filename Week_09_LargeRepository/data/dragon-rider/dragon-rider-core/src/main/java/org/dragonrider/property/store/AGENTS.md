# dragon-rider-core/src/main/java/org/dragonrider/property/store

Property persistence.

- `PropertyStore` : interface; `existProperty`, `createProperty`, `readProperty(name[, default])`, `updateProperty`, `deleteProperty`, `readAllProperties`, `listPropertyNames`, `isEmpty`, `clear`, `importProperties`, `createSchema`.
- `AbstractPropertyStore` : common logic; `importPropertiesFromXmlFile`, update = delete+create, `readProperty(name, default)` catches `PropertyNotFoundException`, `toJson()`.
- `InMemoryPropertyStore` : map-backed store, optionally loaded from an XML file/stream (`setLocation`, `setFileName`).
- `EstateLedger` : JDBC store on a `DataSource` (table DRAGONRIDER_PROPERTIES via `JdbcQueryBuilder`); `createSchema()`.
- `JdbcPropertyMapper` : maps a JDBC `ResultSet` row to a `Property`.
- `package-info.java`.

No subfolders.
