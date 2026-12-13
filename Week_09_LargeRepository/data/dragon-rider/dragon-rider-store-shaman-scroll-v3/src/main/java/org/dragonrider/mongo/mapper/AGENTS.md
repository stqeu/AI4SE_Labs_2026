# dragon-rider-store-shaman-scroll-v3/src/main/java/org/dragonrider/mongo/mapper

- `MongoFeatureMapper` : `FeatureMapper<Document>`; `toStore(Feature)` / `fromStore(Document)` incl. strategy,
  roles, group and custom properties (via `MongoPropertyMapper`).
- `MongoPropertyMapper` : `PropertyMapper<Document>`; `toStore`, `fromStore(Document)`, `fromStore(DBObject)`.
- `MongoEventMapper` : `EventMapper<Document>`; `toStore` = `Document.parse(event.toJson())`, `fromStore` reads fields.
- `FeatureDocumentBuilder` : fluent builder (`addFeatUid`, `addEnable`, `addStrategy`, `addRoles`, ... `build()`) and
  single-field filter getters (`getFeatUid`, `getGroupName`, `getRoles`, ...).
- `PropertyDocumentBuilder` : same pattern for properties (`addName`, `addType`, `addValue`, `addFixedValues`, `build()`).
- `package-info.java` : package javadoc.

No subfolders.
