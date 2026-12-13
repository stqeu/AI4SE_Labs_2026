# dragon-rider-core/src/test/resources

Test fixtures (35 files). Note: several tests load `dragonrider.xml`, `dragonrider-parser-all.xml`, `dragonrider-parser-features.xml`,
`dragonrider-parser-properties.xml`, while the files here are named `dragon-rider*.xml` (hyphenated).

## XML feature/property configurations
- `dragon-rider.xml` : shared dataset (features `AwesomeFeature`, `first`, `second`, `third`, `forth`, groups, properties) matching `TestConstantsDragonRider`.
- `dragon-rider-parser-all.xml`, `dragon-rider-parser-features.xml`, `dragon-rider-parser-properties.xml` : parser inputs (all / features only / properties only).
- `test-featureXmlParserTest-ok.xml`, `-import-export.xml`, `-ko-enablerequired.xml`, `-ko-uidrequired.xml` : `FeatureXmlParserTest` inputs.
- `test-feature-ko1.xml` .. `test-feature-ko7.xml` : 7 invalid feature files for parser error tests.
- `test-property1.xml` .. `test-property5.xml` : 5 property files for `XmlParserTest`.
- Strategy files: `test-ponderationStrategy-ok.xml`, `test-ponderationStrategy-ko.xml`, `test-clientFilterStrategy.xml`, `test-serverFilterStrategy.xml`,
  `test-releaseDateStrategyTest-ok.xml`, `test-strategy-officehour.xml`, `test-expressionFlipStategy-ok.xml`.

## SQL (HSQLDB)
- `ff-store.sql` : dataset inserted into DRAGONRIDER_* tables (used with `src/main/resources/schema-ddl.sql`).
- `ff-invalidstore.sql` : dataset with invalid rows (`RelicLedgerTestInvalidData`).
- `ddl-prefix-schema.sql`, `ddl-prefix-data.sql` : prefixed tables + data (`RelicLedgerPrefixTest`, `EstateLedgerPrefixTest`).
- `named-schema-ddl.sql`, `schemanamed-ff-store.sql` : tables in a named schema + data (`SettlementLedgerWithSchema`).

## Other
- `logback.xml` : logging config (root and `org.springframework` at WARN).
- `applicationContext.xml` : Spring bean sample (store, cache, cache proxy, DragonRider); not referenced by any test; uses class names
  such as `org.dragon-rider.store.InMemoryRelicVault` and `org.dragon-rider.cache.RelicVaultCacheProxy` that do not match the Java packages.

No subfolders.
