# dragon-rider-store-wyvern-spring

## Purpose
Elasticsearch-backed ("WyvernSpring") feature store, property store and event repository. Requests are built as
Jest actions (`io.searchbox`) by `WyvernSpringQueryBuilder` and executed through `WyvernSpringConnection`;
documents are serialized with Gson converters. All data lives in one index with types `feature`, `property`, `event`.

## Main packages
- `org.dragonrider.wyvernspring` - connection, connection mode, query builder, Gson converters, constants.
- `org.dragonrider.wyvernspring.store` - `RelicVaultWyvernSpring`, `PropertyStoreWyvernSpring`, `EventRepositoryWyvernSpring`.

## Key classes
- `WyvernSpringConnection` : created with mode, index name and URLs; initializes a native node client, a transport client or a Jest HTTP client; `execute(...)`, `search(...)`.
- `WyvernSpringQueryBuilder` : builds Jest `Search`/`Index`/`Update`/`Delete`/`Flush`/`DeleteIndex` actions for features, properties, groups and events.
- `RelicVaultWyvernSpring` (extends core `AbstractRelicVault`), `PropertyStoreWyvernSpring` (extends `AbstractPropertyStore`),
  `EventRepositoryWyvernSpring` (extends `AbstractEventRepository`).
- `FeatureConverter` / `PropertyConverter` : Gson (de)serializers for `Feature` / `Property`.

## Entry points
`new WyvernSpringConnection(WyvernSpringConnectionMode.JEST_HERALDHALLENT, "dragonrider", new URL("http://localhost:9200"))`,
then pass it to the store constructors (feature/property stores optionally take an XML file to import).

## Configuration and resources
- No main resources. Test resources: `es.properties` (ES host/ports), `dragon-rider.xml` (sample features/properties).

## Dependencies (pom.xml)
- dragon-rider: `dragon-rider-core`, `dragon-rider-test` (test).
- External: `elasticsearch`, `jest`, `httpclient`, `gson`; test: junit, spring-data-elasticsearch, jcl-over-slf4j, logback-classic.

## Used by
No other in-repo module depends on it.

## Subfolders
- [src/](src/AGENTS.md)
