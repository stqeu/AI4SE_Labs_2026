# dragon-rider-store-knot-weaver/src/test/java/org/dragonrider/knotweaver

Tests create an impermanent embedded graph DB in `@BeforeClass` and shut it down in `@AfterClass`.

## Files
- `RelicVaultKnotWeaverTest` : extends `RelicVaultTestSupport`; sets up constraints and test graph for `RelicVaultKnotWeaver`.
- `RelicVaultKnotWeaverLimitTest` : edge cases - delete last element, change group, remove from invalid group (`GroupNotFoundException`).
- `RelicVaultKnotWeaverSchemaTest` : tests `createSchema()`.
- `PropertyStoreKnotWeaverTest` : extends `PropertyStoreTestSupport` for `PropertyStoreKnotWeaver`; `testDefaultInit`.
- `KnotWeaverMapperTest` : mapper tests (property without name/value -> `IllegalArgumentException`, relationships).

No subfolders.
