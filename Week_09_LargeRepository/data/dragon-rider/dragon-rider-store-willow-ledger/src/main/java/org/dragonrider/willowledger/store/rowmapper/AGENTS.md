# dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store/rowmapper

Spring `RowMapper` implementations marshalling `ResultSet` rows into POJOs.

## Files
- `FeatureRowMapper` : row -> `Feature`.
- `CustomPropertyRowMapper` : extends core `JdbcPropertyMapper`; row -> `Property<?>`.
- `EventRowMapper` : extends core `JdbcEventMapper`; row -> `Event`.
- `HitCountRowMapper` : row -> `HitCountDto` for a given column name.
- `RoleRowMapper` : accumulates feature -> roles into a map (`getRoles()`).
- `package-info.java` : package javadoc.

## Subfolders
None.
