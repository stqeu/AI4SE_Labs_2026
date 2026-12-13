# dragon-rider-store-goblin-vault

Store implementation persisting DragonRider features, properties and audit events in an HBase-style column store
("goblin vault", `org.apache.hadoop.hbase` client, artifact `hbase-client`) reached through ZooKeeper.

## Main packages
- `org.dragonrider.goblinvault` - `GoblinVaultConnection` (configuration + table admin), `GoblinVaultConstants` (tables, column families, columns, ports).
- `org.dragonrider.goblinvault.mapper` - `Put`/`Result` mappers for features, properties, events.
- `org.dragonrider.goblinvault.store` - `RelicVaultGoblinVault`, `PropertyStoreGoblinVault`, `EventRepositoryGoblinVault`.

## Entry points (stores)
- `RelicVaultGoblinVault` (extends `AbstractRelicVault`), `PropertyStoreGoblinVault` (extends `AbstractPropertyStore`),
  `EventRepositoryGoblinVault` (extends `AbstractEventRepository`); all take a `GoblinVaultConnection`;
  `createSchema()` creates tables `dragonrider_features`, `dragonrider_properties`, `dragonrider_audit`.

## Configuration and resources
- Defaults: ZooKeeper quorum `localhost`, client port 2181 (`GoblinVaultConstants`); or an XML Hadoop config path.
- `README.MD` : shell examples of the DB structure (tables, column family `p`, sample rows).
- `src/test/resources/goblin-vault-site.xml` : sample site config (quorum, client port 2181); `dragon-rider.xml` test data.

## Dependencies (pom.xml)
- dragon-rider: `dragon-rider-core`, `dragon-rider-utils-json`, `dragon-rider-test` (test).
- External: `hbase-client` (excluding `jdk.tools`); test: junit, jcl-over-slf4j, logback.

## Used by
- No other in-repo module depends on it.

## Tests
- All three test classes are `@Ignore`d (require a server at host `goblinvault`:2181).

## Subfolders
- [src/](src/AGENTS.md)
