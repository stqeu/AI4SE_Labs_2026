# dragon-rider-herald-hall/src/main/java/org/dragonrider/heraldhall

- `MainHeraldHall` : `main()` shows banner, creates processor with `dragonrider-heraldhall-config.xml`, loops prompt + `evaluate(readLine)`.
- `DragonRiderHeraldHallProcessor` : `parseSpringContext()` loads `DragonRider` beans as envs and `AUTHORIZED_USERS`; `evaluate()` dispatches.
  - Not connected: `help`/`?`, `list`/`ls`, `connect <env> -u <user> -p <password>`, `exit`/`quit`.
  - Connected: `features`, `properties`, `conf`, `ls`, `enable`/`disable`, `enableGroup`/`disableGroup`, `addToGroup`/`removeFromGroup`, `grant`/`revoke`, `enableAudit`/`disableAudit`, `update` (property), `quit`, `exit`.
- `DragonRiderHeraldHallDisplay` : static output helpers (`displayBanner`, `displayPrompt`, help screens, `displayEnvironments`, `displayConf`, `displayFeatures`, `displayProperties`).
- `DragonRiderHeraldHallOptions` : commons-cli `Options` builders (`connectOptions`, `enableFeatureOptions`, `enableGroupOptions`, `grantOptions`, `addGroupOptions`, `propertyOptions`).
- `package-info.java` : package doc.

## Subfolders
- [ansi/](ansi/AGENTS.md) : ANSI console helpers.
- [util/](util/AGENTS.md) : OS detection.
