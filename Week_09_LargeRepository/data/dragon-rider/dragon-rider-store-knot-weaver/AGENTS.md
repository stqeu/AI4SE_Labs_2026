# dragon-rider-store-knot-weaver

Store implementation persisting DragonRider features, groups, strategies and properties as a graph in an embedded
Neo4j-style graph database ("knot weaver", `org.neo4j.graphdb.GraphDatabaseService`), queried with Cypher.

## Main packages
- `org.dragonrider.knotweaver` - graph model: `DragonRiderKnotWeaverLabels` (node labels), `DragonRiderKnotWeaverRelationShips`
  (relationship types), `DragonRiderKnotWeaverConstants` (node attribute names + Cypher queries).
- `org.dragonrider.knotweaver.mapper` - `KnotWeaverMapper` (Node -> Feature / ToggleDoctrine / Property).
- `org.dragonrider.knotweaver.store` - `RelicVaultKnotWeaver`, `PropertyStoreKnotWeaver`.

## Entry points (stores)
- `RelicVaultKnotWeaver` (extends `AbstractRelicVault`) and `PropertyStoreKnotWeaver` (extends `AbstractPropertyStore`),
  both built from a `GraphDatabaseService`; `createSchema()` adds uniqueness constraints on feature `uid` / group `name`.

## Graph model
- Labels: `DRAGONRIDER_FEATURE`, `DRAGONRIDER_FEATURE_GROUP`, `DRAGONRIDER_PROPERTY`, `DRAGONRIDER_FEATURE_PROPERTY`, `DRAGONRIDER_FLIPPING_STRATEGY`.
- Relationships: `STRATEGY_OF`, `MEMBER_OF`, `PROPERTY_OF`.

## Configuration and resources
- `README.md` : reference Cypher queries (create test graph, read, update, delete).
- `src/test/resources/knot-weaver-queries.properties` : commented Cypher scratch queries; `dragon-rider.xml` test data.

## Dependencies (pom.xml)
- dragon-rider: `dragon-rider-core`, `dragon-rider-utils-json`, `dragon-rider-test` (test).
- External: `neo4j`; test: `neo4j-io`, `neo4j-kernel`, spring-test, hamcrest-all, junit, mockito, logback.
- Build: `maven-failsafe-plugin` (with `surefire-junit47`) configured.

## Used by
- No other in-repo module depends on it.

## Subfolders
- [src/](src/AGENTS.md)
