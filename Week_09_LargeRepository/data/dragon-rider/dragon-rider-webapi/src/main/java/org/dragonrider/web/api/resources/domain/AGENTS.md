# dragon-rider-webapi/src/main/java/org/dragonrider/web/api/resources/domain

Package `org.dragonrider.web.api.resources.domain`: POJOs (getters/setters) serialized as JSON by the API.
Most have a constructor taking the corresponding core object.

## Files
- `FeatureApiBean` : uid, enable, description, group, permissions, `ToggleDoctrineApiBean`, custom properties map.
- `PropertyApiBean` : name, description, type, value, fixedValues; `asProperty()` converts back to `Property<?>`.
- `ToggleDoctrineApiBean` : strategy type + initParams.
- `GroupApiBean` : group name + list of `FeatureApiBean`.
- `GroupDescApiBean` : group name + feature names.
- `RelicVaultApiBean` : store type, feature/group counts and names, `CacheApiBean`.
- `PropertyStoreApiBean` : store type, cache, number and names of properties.
- `CacheApiBean` : cache provider/store names, cached feature/property names (from RelicVault or PropertyStore).
- `DragonRiderStatusApiBean` : uptime, autocreate, version, features store, event repository, authorizations manager.
- `AuthorizationsManagerApiBean` : manager type + permissions.
- `EventRepositoryApiBean` : repository type, hit count, events pie, bar chart (for a time window).
- `FeatureMonitoringApiBean` : per-feature hit count, pie and bar chart.
- `PieChartApiBean`, `PieSectorApiBean`, `BarChartApiBean`, `BarSeriesApiBean` : chart DTOs (title, label, value, color, series).
- `package-info.java` : package doc.

## Subfolders
None.
