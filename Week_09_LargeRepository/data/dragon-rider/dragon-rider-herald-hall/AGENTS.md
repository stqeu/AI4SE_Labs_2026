# dragon-rider-herald-hall

Interactive command line interface (CLI) for DragonRider (README: to be used over SSH). Loads `DragonRider` environments
from a Spring XML file and lets an authenticated user list/enable/disable features, groups, roles, audit and properties.

## Main packages
- `org.dragonrider.heraldhall` : `MainHeraldHall` (main), `DragonRiderHeraldHallProcessor` (command dispatch), `DragonRiderHeraldHallDisplay` (output), `DragonRiderHeraldHallOptions` (commons-cli options).
- `org.dragonrider.heraldhall.ansi` : ANSI colored console output (`AnsiTerminal`, color/attribute enums).
- `org.dragonrider.heraldhall.util` : OS detection.

## Entry points
- `MainHeraldHall.main()` : REPL reading `System.in`; config file `dragonrider-heraldhall-config.xml` (classpath).
- `exec-maven-plugin` in pom (`mvn clean compile exec:java`), mainClass `org.dragon-rider.herald-hall.MainHeraldHall`.
- Spring context must define `DragonRider` beans (one per environment) and optional `AUTHORIZED_USERS` map (user -> password).

## Configuration and resources
- `src/license/` : license-maven-plugin header template.
- `src/test/resources/` : sample config, features file and a Windows start script.

## Dependencies
- dragon-rider: `dragon-rider-rune-ward`, `dragon-rider-store-rune-coffer` (code itself imports only core packages).
- Other: jansi, jcl-over-slf4j, logback-classic, commons-cli, commons-lang; junit (test).

## Used by
- No in-repo users.

## Files
- `README.md` : usage (`connect dev -u admin -p admin`).
- `pom.xml` : module build.

## Subfolders
- [src/](src/AGENTS.md)
