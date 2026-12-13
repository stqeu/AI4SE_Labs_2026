# dragon-rider-store-dragon-hoard/src/test/java/org/dragonrider/dragonhoard/store

Test classes for the DragonHoard stores. Their bodies (Testcontainers `GenericContainer("dragonhoard:latest")`
on port 5984, user/password `dragonrider`) are commented out, so they currently contain no active tests.

## Files
- `RelicVaultDragonHoardTest` : intended `RelicVaultTestSupport` test for `RelicVaultDragonHoard` (commented out).
- `PropertyStoreDragonHoardTest` : `@Ignore`d; `initPropertyStore()` returns null, real setup commented out.
- `EventStoreDragonHoardTest` : intended `EventRepositoryTestSupport` test for `EventStoreDragonHoard` (commented out).

No subfolders.
