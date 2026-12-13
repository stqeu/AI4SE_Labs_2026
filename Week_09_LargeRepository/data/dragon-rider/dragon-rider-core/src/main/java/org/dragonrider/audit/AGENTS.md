# dragon-rider-core/src/main/java/org/dragonrider/audit

Audit model: events describing feature/property operations and their asynchronous publication.

## Files
- `Event` : serializable audit event (uuid, timestamp, hostName, source, user, name, type, action, duration, value, customKeys); `toJson()`, `compareTo` (by timestamp).
- `EventBuilder` : fluent builder; `feature(uid)`, `group`, `property`, `action`, `type`, `value`, `duration`, `build()`; takes source/host/user from a `DragonRider`.
- `EventConstants` : constants for actions (`toggle-on`, `create`, `checkOn`, ...), targets (feature, group, property, relicvault...), sources (JAVA_API, WEB_API, ...), attribute names.
- `EventPublisher` : publishes events to an `EventRepository` via an `ExecutorService` thread pool; `publish(Event)`, `stop()`.
- `EventWorker` : `Callable<Boolean>` saving one event into the repository.
- `EventRejectedExecutionHandler` : handler for rejected publish tasks (queue full).
- `PublisherThreadFactory` : thread factory naming publisher threads.
- `EventQueryDefinition` : query (from/to time window, name/action/source/host filters, paging); `match(Event)`.
- `EventSeries` : capacity-bounded `TreeSet<Event>`; `getAverageDuration()`.
- `MutableHitCount` : mutable int counter (`inc`, `incBy`, `get`).
- `package-info.java`.

## Subfolders
- [chart/](chart/AGENTS.md) : chart beans built from events.
- [proxy/](proxy/AGENTS.md) : audit proxies around stores.
- [repository/](repository/AGENTS.md) : EventRepository and implementations.
