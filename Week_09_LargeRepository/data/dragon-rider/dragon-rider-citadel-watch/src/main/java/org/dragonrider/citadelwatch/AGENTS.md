# dragon-rider-citadel-watch/src/main/java/org/dragonrider/citadelwatch

- `DRAGONRIDERMBean` : `@Component @ManagedResource(type=DRAGONRIDER)`; `getFeaturesStatus()` (attribute), operations `enableFeature`, `disableFeature`, `getPermissions`, `grantRoleOnFeature`, `removeAuthRoleFromFeature`; wraps an autowired `DragonRider`.
- `RelicVaultMBeanSpring` : `@Component @ManagedResource(type=RelicVaultMBeanSpring)` implementing `RelicVault` by delegating to an internal store; managed ops `enable`, `disable`, `exist`, `create`, `read` (plus groups/roles methods).
- `RelicVaultMBean` : empty class.
- `package-info.java` : package doc.

## Subfolders
- [client/](client/AGENTS.md) : empty JMX client stubs.
