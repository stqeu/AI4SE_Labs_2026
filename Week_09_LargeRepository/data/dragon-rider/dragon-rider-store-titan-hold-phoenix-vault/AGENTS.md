# dragon-rider-store-titan-hold-phoenix-vault

## Purpose
Feature store and property store backed by Amazon DynamoDB ("PhoenixVault", AWS SDK v1 document API).
Features are stored one item per feature (hash key `featureUid`, GSI on `groupName`); properties one item per property (hash key `name`).

## Main packages
- `org.dragonrider.phoenixvault` - shared base client `PhoenixVaultClient<T>` and `PhoenixVaultConstants`.
- `org.dragonrider.phoenixvault.feature` - `RelicVaultPhoenixVault`, `FeaturePhoenixVaultClient`, `FeaturePhoenixVaultMapper`.
- `org.dragonrider.phoenixvault.property` - `PropertyStorePhoenixVault`, `PropertyPhoenixVaultClient`, `PropertyPhoenixVaultMapper`.

## Key classes
- `RelicVaultPhoenixVault` : feature store (extends core `AbstractRelicVault`); CRUD, enable/disable, groups, roles; `createSchema()` creates the table.
- `PropertyStorePhoenixVault` : property store (extends core `AbstractPropertyStore`); CRUD, `updateProperty(name, value)`, `createSchema()`.
- `PhoenixVaultClient<T>` : wraps `AmazonDynamoDB`/`DynamoDB` `Table`; loads optional `dragonrider-phoenixvault.properties` from the classpath (table name, billing mode, RCU/WCU).
- `FeaturePhoenixVaultMapper` / `PropertyPhoenixVaultMapper` : convert `Feature` / `Property` <-> DynamoDB `Item` (strategy and custom properties as JSON via utils-json parsers).

## Entry points
Instantiate stores directly; no-arg constructors use `AmazonDynamoDBClientBuilder.defaultClient()` and default table names
`dragonrider-features` / `dragonrider-properties`; other constructors accept a table name and/or an `AmazonDynamoDB` client.

## Configuration and resources
- `src/main/config/*.json` : AWS CLI `create-table` input for feature and property tables.
- `src/site/` : Maven site template, xdoc index page, image.
- Test resource `dragon-rider-phoenix-vault.properties` : table names and PROVISIONED billing (rcu 10 / wcu 8).
  Note: its file name and key prefix (`dragon-rider.store.phoenix-vault.*`) differ from `PhoenixVaultConstants` (`dragonrider-phoenixvault.properties`, `dragonrider.store.phoenixvault.*`).

## Dependencies (pom.xml)
- dragon-rider: `dragon-rider-core`, `dragon-rider-utils-json`, `dragon-rider-test` (test).
- External: `aws-java-sdk-dynamodb`, `httpclient`, `slf4j-api`; test: junit, mockito-core, localstack-utils, spring-test, logback.

## Used by
No other in-repo module depends on it.

## Subfolders
- [src/](src/AGENTS.md)
