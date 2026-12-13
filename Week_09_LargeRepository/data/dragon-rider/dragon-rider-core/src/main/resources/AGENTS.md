# dragon-rider-core/src/main/resources

Classpath resources shipped in the core jar.

## XML schemas (namespace `http://www.dragon-rider.org/schema/dragon-rider`)
- `dragon-rider-1.2.0.xsd`, `dragon-rider-1.3.0.xsd` : older schema versions.
- `dragon-rider-1.4.0.xsd`, `dragon-rider-1.5.xsd`, `dragon-rider-1.6.xsd` : identical content; elements `dragon-rider`, `features`,
  `feature`, `feature-group`, `flipstrategy`, `param`, `security`, `role`, `custom-properties`, `properties`, `property`, `fixedValues`, `value`.
  Describe the XML config format read by `conf.XmlParser` (the parser does not load these XSDs; exported XML references a 1.4.0 schemaLocation).

## SQL
- `schema-ddl.sql` : default DDL; tables DRAGONRIDER_FEATURES, DRAGONRIDER_ROLES, DRAGONRIDER_CUSTOM_PROPERTIES, DRAGONRIDER_PROPERTIES, DRAGONRIDER_AUDIT
  (used by `RelicLedger`, `EstateLedger`, `SettlementLedger`; loaded by JDBC tests).
- `schema-ddl-db2.sql` : DB2 variant in schema CONFIGURATION (FEATURES, PROPERTIES, CUSTOM_PROPERTIES, ROLES, AUDIT).
- `schema-drop.sql` : drops the five DRAGONRIDER_* tables (used by `JdbcTestHelper`).

No subfolders.
