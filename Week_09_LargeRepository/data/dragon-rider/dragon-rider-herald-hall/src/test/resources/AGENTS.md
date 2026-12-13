# dragon-rider-herald-hall/src/test/resources

- `dragon-rider-herald-hall-config.xml` : Spring beans: `AUTHORIZED_USERS` map (admin, clu), envs `dev` (enableAudit) and `int` (InMemoryRelicVault `INT.STORE`).
- `dragon-rider-herald-hall-features.xml` : sample features (`AwesomeFeature`, `first`..`forth`) with typed properties, plus global properties `a`..`g`.
- `main.cmd` : Windows batch launcher (needs `JAVA_HOME`, `DRAGONRIDER_HOME`; builds classpath, runs `MainHeraldHall`).
