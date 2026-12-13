# dragon-rider-store-ember-ledger/src/main/java/org/dragonrider/emberledger

Package `org.dragonrider.emberledger`.

## Files
- `DragonRiderPolledConfigurationSource` : implements `PolledConfigurationSource`. `poll(check, arg)` reads
  `readAllProperties()` from the wrapped `PropertyStore` and returns `PollResult.createFull(map)` with `asString()`
  values; throws `IllegalStateException` if store is null. `getDragonRiderStore()` / `setDragonRiderStore()`.
- `PropertyStoreEmberLedger` : extends `PropertyStoreGuildCharter`. Ctor `(AbstractConfiguration)` calls
  `ConfigurationManager.install(dc)` if not installed; ctor `(PropertyStore)` wraps it in a `DragonCharter`.

No subfolders.
