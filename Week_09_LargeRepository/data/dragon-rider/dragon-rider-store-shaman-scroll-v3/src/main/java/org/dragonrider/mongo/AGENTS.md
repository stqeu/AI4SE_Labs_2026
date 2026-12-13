# dragon-rider-store-shaman-scroll-v3/src/main/java/org/dragonrider/mongo

MongoDB ("ShamanScroll") integration root package.

- `ShamanScrollConstants` : defaults `DEFAULT_DBNAME` ("dragonrider"), `DEFAULT_FEATURE_COLLECTION`
  ("dragonrider_feature"), `DEFAULT_PROPERTY_COLLECTION`, `DEFAULT_EVENT_COLLECTION`; document field names
  (`FEATURE_UUID` = "_id", `enable`, `description`, `strategy`, `expression`, `groupname`, `roles`,
  `customProperties`, property `name`/`type`/`value`/`fixedValues`) and `MONGO_SET`.

## Subfolders
- [mapper/](mapper/AGENTS.md) : entity <-> BSON `Document` mapping.
- [store/](store/AGENTS.md) : store implementations.
