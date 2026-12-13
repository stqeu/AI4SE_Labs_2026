# dragon-rider-core/src/test/java/org/dragonrider/test/property

Property model and property store tests.

- `AbstractPropertyStoreJunitTest` : abstract contract test (39 tests) for any `PropertyStore`; subclasses implement `initPropertyStore()`. Reused by store modules.
- `InMemoryPropertiesStoreTest` : contract + extra tests on `InMemoryPropertyStore`.
- `EstateLedgerTest`, `EstateLedgerPrefixTest` : contract on JDBC `EstateLedger` (default and prefixed tables).
- `EstateLedgerSchemaTest`, `EstateLedgerErrorTest` : schema creation and SQL error handling (Mockito).
- `PropertyTest` (31 tests) : typed property classes; `MultiValuedPropertyTest` : list/set properties; `PropertyFactoryTest` : `PropertyFactory`.
- `CardinalPoint` : sample custom `Property<Point>` used in tests.

No subfolders.
