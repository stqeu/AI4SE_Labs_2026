# dragon-rider-store-wyvern-spring/src/test/java/org/dragonrider/wyvernspring/store

All classes are `@Ignore`d; each starts an `EmbeddedWyvernSpringServer` in a `TemporaryFolder` and connects via Jest to
`http://localhost:9200`, index `dragonrider`.

## Files
- `RelicVaultWyvernSpringTest` : `RelicVaultTestSupport` (dragon-rider-test) on `RelicVaultWyvernSpring`.
- `PropertyStoreWyvernSpringTest` : `PropertyStoreTestSupport` on `PropertyStoreWyvernSpring`.
- `EventRepositoryWyvernSpringTest` : `EventRepositoryTestSupport` on `EventRepositoryWyvernSpring`.

## Subfolders
None.
