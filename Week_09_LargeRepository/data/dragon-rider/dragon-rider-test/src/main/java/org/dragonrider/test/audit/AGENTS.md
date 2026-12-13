# dragon-rider-test/src/main/java/org/dragonrider/test/audit

## Files
- `EventRepositoryTestSupport` (abstract) : contract tests for `EventRepository` implementations.
  Subclasses implement `initRepository()`. Helpers `generateFeatureUsageEvent`, `generateRandomFeatureUsageEvent`,
  `populateRepository(from, to, total)`. Tests: save event/audit trail, bar charts, hit counts (feature/source/user/host),
  search, usage history, `getEventByUID`, `purgeEvents`, limit of event series.

## Subfolders
None.
