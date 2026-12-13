# dragon-rider-core/src/main/java/org/dragonrider/strategy/time

Time-based strategies.

- `ReleaseDateFlipStrategy` : param `releaseDate` (format `yyyy-MM-dd-HH:mm`); feature on once the date is reached.
- `OfficeHourStrategy` : params per weekday (`monday`..`sunday`, intervals like `08:00-12:00`), `publicHolidays`, `specialOpenings`; context key `overridedDate`;
  `parseIntervalsExpression`, `matches(Calendar, intervals)`.
- `HourInterval` : from/to hour interval (`HH:mm-HH:mm`); `matches()`/`matches(Calendar)`.
- `package-info.java`.

No subfolders.
