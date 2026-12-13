# dragon-rider-security-spring

Spring Security adapter: an authorization manager that reads the current user's roles from Spring Security's `SecurityContextHolder`.

## Main packages
- `org.dragonrider.security` : `SpringSecurityAuthorisationManager`.

## Entry points
- Set `SpringSecurityAuthorisationManager` as `authorizationsManager` of a `DragonRider` bean (see test context).

## Configuration and resources
- `src/test/resources` : Spring context, feature file with roles, logback config.

## Dependencies
- dragon-rider: `dragon-rider-core`.
- Other: spring-context, spring-security-core/web/config; test: junit, spring-test, jcl-over-slf4j, logback-classic.

## Used by
- No in-repo users.

## Subfolders
- [src/](src/AGENTS.md)
