# dragon-rider-strategy-oracle-brew/src/main/java/org/dragonrider/oraclebrew

- `DragonRiderOracleBrewToggleDoctrine` : extends `RevolvingDoctrine`; constructors take a kbase session name or a set of rule files; `init()` reads init params `basename` / `ruleFiles`; `evaluate(uid, store, ctx)` delegates to the service.
- `DragonRiderOracleBrewService` : static singleton; `initFromBaseName()` (KIE classpath container session), `initFromRulesFiles()` (KieHelper, STREAM mode, pseudo clock); `evaluate(request)` sets global `store`, inserts the request, fires rules, returns `isToggled()`.
- `DragonRiderOracleBrewRequest` : fact object (featureName, relicVault, executionContext, `toggled`, `evaluated`) modified by rules.
- `package-info.java` : package doc.
