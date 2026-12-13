# dragon-rider-core/src/main/java/org/dragonrider/conf

XML configuration import/export.

- `XmlParser` : parses dragon-rider XML (features, groups, flipstrategy params, security roles, custom properties, properties) into `XmlConfig`;
  `parseConfigurationFile(InputStream)`, `parseFeaturesTag`, `exportFeatures`, `exportProperties`, `exportAll`, `escapeXML`; `getDocumentBuilder()` disables external entities (XXE hardening).
- `XmlConfig` : result bean holding `Map<String, Feature>` and `Map<String, Property<?>>`.
- `XmlParserErrorHandler` : SAX `ErrorHandler`; rethrows errors and fatal errors, ignores warnings.
- `package-info.java`.

No subfolders.
