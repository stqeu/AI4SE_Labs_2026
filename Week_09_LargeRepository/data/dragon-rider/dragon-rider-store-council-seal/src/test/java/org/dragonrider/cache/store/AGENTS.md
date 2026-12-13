# dragon-rider-store-council-seal/src/test/java/org/dragonrider/cache/store

Tests against an embedded Consul process (custom config, HTTP port 8800). Both classes are `@Ignore`d.

## Files
- `RelicVaultCouncilSealEmbeddedTest` : extends `RelicVaultTestSupport`; starts embedded Consul in `@BeforeClass`,
  builds `RelicVaultCouncilSeal` on `http://localhost:8800`, closes process in `@AfterClass`.
- `PropertyStoreCouncilSealEmbeddedTest` : same setup for `PropertyStoreCouncilSeal` (extends `PropertyStoreTestSupport`),
  imports `dragonrider.xml`.

## Subfolders
- [it/](it/AGENTS.md) : integration tests against a running Consul.
