# dragon-rider-citadel-watch

JMX support: Spring `@ManagedResource` MBeans exposing DragonRider features (status, enable/disable, roles).

## Main packages
- `org.dragonrider.citadelwatch` : `DRAGONRIDERMBean`, `RelicVaultMBeanSpring`, placeholder `RelicVaultMBean`.
- `org.dragonrider.citadelwatch.client` : empty placeholder client classes.

## Entry points
- `DRAGONRIDERMBean` : `@Component`, ObjectName `org.dragonrider.citadelwatch:type=DRAGONRIDER` (README shows `org.dragon-rider.citadel-watch:type=DRAGONRIDER`).
- `RelicVaultMBeanSpring` : `@Component`, ObjectName `org.dragonrider.citadelwatch:type=RelicVaultMBeanSpring`.
- Exported by a Spring `MBeanExporter` with annotation-based assembler (see test context / README).

## Configuration and resources
- `README.md` : attributes/operations and Spring XML setup.
- `src/test/resources` : test Spring context and feature file.

## Dependencies
- dragon-rider: `dragon-rider-core` (compile), `dragon-rider-test` (test).
- Other: spring-context; test: junit, spring-test, jcl-over-slf4j, logback-classic.

## Used by
- No in-repo users.

## Subfolders
- [src/](src/AGENTS.md)
