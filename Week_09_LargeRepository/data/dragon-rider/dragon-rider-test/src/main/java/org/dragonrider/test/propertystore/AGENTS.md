# dragon-rider-test/src/main/java/org/dragonrider/test/propertystore

Superclasses to test property stores.

## Files
- `PropertyStoreTestSupport` (abstract) : contract tests for `PropertyStore`; subclasses implement
  `initPropertyStore()`. Covers exist, create (simple, log level, date, duplicates, null), read (incl. fixed values),
  update (KO cases, invalid value, OK), delete, `listPropertyNames`, `readAllProperties`, `clear`.
- `package-info.java` : package doc.

## Subfolders
None.
