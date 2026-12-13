# dragon-rider-store-sorceress-chronicle/src/main/resources

- `ddl-create.-cql.sql` : reference CQL: keyspace (SimpleStrategy, RF 3), tables `features` (UID, ENABLE, DESCRIPTION,
  STRATEGY, GROUPNAME, ROLES set, PROPERTIES map), `properties` (UID, CLAZZ, VALUE, DESCRIPTION, FIXEDVALUES),
  `audit` (uid, date, time, type, name, action, hostName, source, duration, user, value, custom) and sample audit inserts.
  Not loaded by code; stores create their schema via `createSchema()`.

No subfolders.
