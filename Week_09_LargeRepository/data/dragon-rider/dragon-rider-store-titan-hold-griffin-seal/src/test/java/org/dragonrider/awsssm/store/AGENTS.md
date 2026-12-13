# dragon-rider-store-titan-hold-griffin-seal/src/test/java/org/dragonrider/awsssm/store

Both classes extend `PropertyStoreTestSupport` (dragon-rider-test), create the store with path `/Dev/dragonrider`
(real AWS SSM) and are annotated `@Ignore`.

## Files
- `PropertyStoreTitanHoldGRIFFINSEALTest` : bad-path validation, read, update and clear tests.
- `PropertyStoreTitanHoldGRIFFINSEALIT` : same as above plus XML loading tests (`loadXML`, `loadXMLNotExist`).

## Subfolders
None.
