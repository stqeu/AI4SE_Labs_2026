# dragon-rider-store-phoenix-nest

## Purpose
Redis-backed (Jedis client) persistence for dragon-rider: feature store (`RelicVault`), property store,
event repository (audit trail / feature usage) and a distributed cache manager. "PhoenixNest" is the
project's name for Redis.

## Main packages (src/main/java/org/dragonrider)
- `phoenixnest` : connection handling (`PhoenixNestConnection`, Jedis pool) and Redis key constants.
- `store` : `RelicVaultPhoenixNest`, `PropertyStorePhoenixNest`, `EventRepositoryPhoenixNest`.
- `cache` : `DragonRiderCacheManagerPhoenixNest` (implements core `DRAGONRIDERCacheManager`).

## Key classes
- `PhoenixNestConnection` : wraps a `Pool<Jedis>` (host/port/password/ssl, default localhost:6379, pool max 8); `getJedis()`, `destroyPool()`.
- `RelicVaultPhoenixNest` : features stored as JSON under `DRAGONRIDER_FEATURE_<uid>` plus set `DRAGONRIDER_FEATURE_MAP`; CRUD, roles, groups.
- `PropertyStorePhoenixNest` : properties as JSON under `DRAGONRIDER_PROPERTY_<name>` plus set `DRAGONRIDER_PROPERTY_MAP`.
- `EventRepositoryPhoenixNest` : events serialized with Jackson into Redis sorted sets (score = timestamp), hit counts, time series, audit trail.
- `DragonRiderCacheManagerPhoenixNest` : cache with TTL (`DEFAULT_TTL`), parses entries with utils-json parsers.

## Entry points
Stores/cache are instantiated directly (constructors with host/port or a `PhoenixNestConnection`);
there is no Spring config or servlet in main code.

## Configuration and resources
- No main resources. Test resources: `dragon-rider.xml` (sample features), `logback.xml`,
  `test-phoenix-nest-applicationContext.xml` (license header only).
- Tests are `*TestIT` integration tests needing a running Redis.

## Dependencies (dragon-rider modules, from pom.xml)
- `dragon-rider-core`, `dragon-rider-utils-json`, `dragon-rider-test` (test scope). External: `jedis`, `jansi`.

## Used by
No other in-repo module depends on it.

## Subfolders
- [src/](src/AGENTS.md)
