# dragon-rider-store-goblin-vault/src/main/java/org/dragonrider/goblinvault

Package `org.dragonrider.goblinvault`.

## Files
- `GoblinVaultConnection` : holds a Hadoop `Configuration`. Ctors: default (localhost:2181), `(xmlConf, check)`,
  `(check)`, `(zooKeeperQuorum, clientPort, check)`, `(Configuration, check)`. `checkGoblinVaultConfiguration()`
  (`IllegalArgumentException` if server unreachable), `createTable(name, columnFamilies)`, `truncateTable(name)`,
  `listTablesName()`, `getConfig()`.
- `GoblinVaultConstants` : config param names/defaults (ZooKeeper quorum/port, master/region/rest/thrift ports);
  features table `dragonrider_features` (CF `f` core, `p` properties; columns UID, ENABLE, DESCRIPTION, GROUPNAME,
  STRATEGY, EXPRESSION, ROLES, PROPERTIES); properties table `dragonrider_properties` (UID, CLAZZ, VALUE, FIXEDVALUES,
  FEAT_UID, DESCRIPTION); audit table `dragonrider_audit` (CF `evt`) and event columns; `byte[]` variants of each.

## Subfolders
- [mapper/](mapper/AGENTS.md) : entity <-> HBase `Put`/`Result` mappers.
- [store/](store/AGENTS.md) : store implementations.
