# dragon-rider-store-goblin-vault/src/test/java/org/dragonrider/goblinvault

All classes are `@Ignore`d; they connect to host `goblinvault`, port 2181 without config check.

## Files
- `RelicVaultGoblinVaultTest` : extends `RelicVaultTestSupport` for `RelicVaultGoblinVault`.
- `PropertyStoreGoblinVaultTest` : extends `PropertyStoreTestSupport` for `PropertyStoreGoblinVault`; adds `testCreateSchema`.
- `EventRepositoryGoblinVaultTest` : extends `EventRepositoryTestSupport` for `EventRepositoryGoblinVault` (calls `createSchema`).

No subfolders.
