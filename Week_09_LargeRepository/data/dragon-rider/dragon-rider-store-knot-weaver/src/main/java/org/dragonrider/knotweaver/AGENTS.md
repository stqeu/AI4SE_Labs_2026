# dragon-rider-store-knot-weaver/src/main/java/org/dragonrider/knotweaver

Package `org.dragonrider.knotweaver`: graph model constants shared by mapper and stores.

## Files
- `DragonRiderKnotWeaverLabels` : enum implementing neo4j `Label` - `DRAGONRIDER_FEATURE`, `DRAGONRIDER_FEATURE_GROUP`,
  `DRAGONRIDER_PROPERTY`, `DRAGONRIDER_FEATURE_PROPERTY`, `DRAGONRIDER_FLIPPING_STRATEGY`.
- `DragonRiderKnotWeaverRelationShips` : enum implementing `RelationshipType` - `STRATEGY_OF`, `MEMBER_OF`, `PROPERTY_OF`.
- `DragonRiderKnotWeaverConstants` : node attribute names (`uid`, `enable`, `roles`, `description`, `type`, `initParams`,
  `name`, `value`, `fixedValues`) and Cypher query strings (`QUERY_CYPHER_EXISTS`, `_READ_FEATURE`, `_READ_ALL`,
  `_ENABLE`/`_DISABLE`, `_ADD_ROLE`, `_ADDTO_GROUP`, `_ENABLE_GROUP`, `QUERY_READ_GROUPS`, delete queries, ...).
- `package-info.java` : package javadoc.

## Subfolders
- [mapper/](mapper/AGENTS.md)
- [store/](store/AGENTS.md)
