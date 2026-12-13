# dragon-rider-store-titan-hold-griffin-seal/src/main/java/org/dragonrider/awsssm/store

Package `org.dragonrider.awsssm.store`.

## Files
- `PropertyStoreTitanHoldGRIFFINSEAL` : AWS SSM Parameter Store property store (extends `AbstractPropertyStore`).
  Key methods: `existProperty`, `createProperty` / `updateProperty` (via private `createOrUpdate` -> `PutParameterRequest`,
  overwrite flag; maps `ParameterAlreadyExistsException` to `PropertyAlreadyExistException`), `readProperty` (returns `EstateScroll`,
  maps `ParameterNotFoundException` to `PropertyNotFoundException`), `deleteProperty`, `readAllProperties`,
  `listPropertyNames`, `clear` (`DeleteParametersRequest`), `loadFromXMLFile`, `loadFromXMLFileStream`.
  Parameters are listed with `GetParametersByPath` (non-recursive) under the configured path.

## Subfolders
None.
