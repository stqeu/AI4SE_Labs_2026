# dragon-rider-core/src/main/java/org/dragonrider/mapper

Generic mapping contracts between Java beans and store-native objects (used by key/value stores and store modules).

- `Mapper<JAVA_OBJ, STORE_OBJ>` : `toStore(bean)`, `fromStore(storeObj)`.
- `FeatureMapper<S>` : `Mapper<Feature, S>`.
- `PropertyMapper<S>` : `Mapper<Property<?>, S>`.
- `EventMapper<S>` : `Mapper<Event, S>`.
- `package-info.java`.

No subfolders.
