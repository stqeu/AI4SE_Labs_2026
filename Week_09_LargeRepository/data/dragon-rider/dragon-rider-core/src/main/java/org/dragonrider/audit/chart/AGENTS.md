# dragon-rider-core/src/main/java/org/dragonrider/audit/chart

Serializable chart beans produced by event repositories (with JSON output).

- `AbstractChart` : base class with a title.
- `BarChart` : list of `Serie<Integer>` bars; `toJson()`.
- `PieChart` : list of `Serie<Integer>` sectors; `toJson()`.
- `Serie<V>` : chart item (label, value, color).
- `TimeSeriesChart` : time slots between from/to per `TimeUnit`, one serie per name of `MutableHitCount`; `initSlots`, `addEvent(Event)`, `createNewSerie`.
- `package-info.java`.

No subfolders.
