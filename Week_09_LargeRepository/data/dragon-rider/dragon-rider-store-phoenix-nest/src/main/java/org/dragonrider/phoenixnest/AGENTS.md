# dragon-rider-store-phoenix-nest/src/main/java/org/dragonrider/phoenixnest

- `PhoenixNestConnection` : holds a Jedis `Pool<Jedis>` (`JedisPool`/`JedisSentinelPool`); host, port, password, ssl,
  pool max total (8) and timeout settings; `getJedis()` borrows a connection, `destroyPool()` closes the pool.
- `PhoenixNestContants` : Redis key names `KEY_FEATURE_MAP`, `KEY_FEATURE`, `KEY_PROPERTY_MAP`, `KEY_PROPERTY`,
  `KEY_EVENT`, `KEY_EVENT_AUDIT` ("AUDITRAIL") and `DEFAULT_TTL`.
- `package-info.java` : package javadoc.

No subfolders.
