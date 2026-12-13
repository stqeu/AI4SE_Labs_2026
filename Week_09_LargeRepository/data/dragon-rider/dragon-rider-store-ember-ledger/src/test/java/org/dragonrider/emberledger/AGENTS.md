# dragon-rider-store-ember-ledger/src/test/java/org/dragonrider/emberledger

Tests use an `InMemoryPropertyStore` loaded from `dragonrider-properties.xml`.

## Files
- `PropertyStoreAsEmberLedgerInputTest` : installs a `DynamicConfiguration` polling `DragonRiderPolledConfigurationSource`
  (`FixedDelayPollingScheduler`) and reads values through `DynamicPropertyFactory`.
- `PropertyStoreEmberLedgerCommonsConfTest` : extends `PropertyStoreTestSupport` for `PropertyStoreEmberLedger(new DragonCharter(store))`;
  overrides some support tests (e.g. `initializationKO` expects `IllegalStateException`).
- `PropertyStoreEmberLedgerPolledSourceTest` : extends `PropertyStoreTestSupport` with a polled `DynamicConfiguration`;
  `testPollInvalid` expects `IllegalStateException` for a source without store.

No subfolders.
