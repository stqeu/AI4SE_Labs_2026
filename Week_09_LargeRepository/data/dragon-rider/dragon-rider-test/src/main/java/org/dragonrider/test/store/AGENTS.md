# dragon-rider-test/src/main/java/org/dragonrider/test/store

Superclasses to test feature stores.

## Files
- `RelicVaultTestSupport` (abstract) : main contract suite for `RelicVault` implementations (~90 tests).
  Subclasses implement `initStore()`; `enablePause()` can be overridden. Uses `TEST_FEATURES_FILE` dataset via
  an `InMemoryRelicVault` default store. Covers read/readAll, enable/disable, create/delete/update, grant/remove role,
  groups (exist, enable, disable, read, add/remove, readAll), toggle doctrine and custom property updates, clear,
  null/empty/not-found error cases.
- `package-info.java` : package doc.

## Subfolders
None.
