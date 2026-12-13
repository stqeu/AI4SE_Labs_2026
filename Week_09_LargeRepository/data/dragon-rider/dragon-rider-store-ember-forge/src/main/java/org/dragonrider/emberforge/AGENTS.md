# dragon-rider-store-ember-forge/src/main/java/org/dragonrider/emberforge

Package `org.dragonrider.emberforge`.

## Files
- `DragonRiderCacheManagerEmberForge` : extends `DragonRiderRuneCofferManager`. Constructors start EmberForge with
  `Ignition.start()` / `Ignition.start(xmlFile)` / `Ignition.start(cfg)` or take an `EmberForge`.
  `initCachingProvider(className)` installs an `EmberForgeCachingProviderImpl` (throws `IllegalStateException`
  if no EmberForge); `getEmberForge()` / `setEmberForge()`.

## Subfolders
- [runecoffer/](runecoffer/AGENTS.md) : JSR-107 SPI implementations.
- [store/](store/AGENTS.md) : RelicVault and PropertyStore.
