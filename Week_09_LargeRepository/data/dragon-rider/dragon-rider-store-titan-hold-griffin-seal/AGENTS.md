# dragon-rider-store-titan-hold-griffin-seal

## Purpose
Property store backed by AWS Systems Manager (SSM) Parameter Store ("TitanHold GriffinSeal"). Each dragon-rider
property is stored as an SSM `String` parameter named `<path>/<propertyName>`. Property store only (no feature store).

## Main packages
- `org.dragonrider.awsssm.store` - `PropertyStoreTitanHoldGRIFFINSEAL`.

## Key classes
- `PropertyStoreTitanHoldGRIFFINSEAL` : extends core `AbstractPropertyStore`; wraps an `AWSSimpleSystemsManagement`
  client and a base path (must start with `/` and not end with `/`). Implements create/read/update/delete,
  `readAllProperties`, `listPropertyNames`, `clear` via SSM Get/Put/Delete/GetParametersByPath calls;
  `loadFromXMLFile` / `loadFromXMLFileStream` import properties parsed by core `XmlParser`.

## Entry points
Instantiate directly: `new PropertyStoreTitanHoldGRIFFINSEAL(path)` (uses `AWSSimpleSystemsManagementClientBuilder.defaultClient()`)
or `new PropertyStoreTitanHoldGRIFFINSEAL(client, path)`. No servlets/Spring config.

## Configuration and resources
- No main resources; AWS credentials/region come from the AWS SDK default chain.
- Test resource `dragon-rider-properties.xml`: sample properties `c`..`g` for XML import tests.

## Dependencies (pom.xml)
- dragon-rider: `dragon-rider-core`, `dragon-rider-test` (test).
- External: `aws-java-sdk-ssm`, `httpclient`; test: junit, mockito-core, spring-test, jcl-over-slf4j, logback-classic.

## Used by
No other in-repo module depends on it.

## Subfolders
- [src/](src/AGENTS.md)
