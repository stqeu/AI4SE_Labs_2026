# dragon-rider-strategy-oracle-brew

Toggle doctrine (flipping strategy) that evaluates features with Drools/KIE rules.

## Main packages
- `org.dragonrider.oraclebrew` : `DragonRiderOracleBrewToggleDoctrine`, `DragonRiderOracleBrewService`, `DragonRiderOracleBrewRequest`.

## Entry points
- `DragonRiderOracleBrewToggleDoctrine` : set on a feature programmatically or via `<flipstrategy class=...>` in a feature XML with init param `basename` (kmodule ksession) or `ruleFiles` (comma-separated DRL files).

## Configuration and resources
- Test resources: `META-INF/kmodule.xml`, sample DRL rule, two feature XML files.
- pom: maven-compiler-plugin configured.

## Dependencies
- dragon-rider: `dragon-rider-core`.
- Other: drools-core, drools-compiler (`${oracle-brew.version}`); junit (test).

## Used by
- No in-repo users.

## Subfolders
- [src/](src/AGENTS.md)
