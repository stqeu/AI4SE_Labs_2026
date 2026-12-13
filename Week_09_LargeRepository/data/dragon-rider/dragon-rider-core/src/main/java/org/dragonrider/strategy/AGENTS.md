# dragon-rider-core/src/main/java/org/dragonrider/strategy

Built-in `ToggleDoctrine` implementations (set on a `Feature`, evaluated by `DragonRider.check`).

- `RevolvingDoctrine` : abstract base; stores init params, `init(featureName, params)`, `assertRequiredParameter`, `getType()`, `toJson()`.
- `PonderationStrategy` : param `weight`; returns `Math.random() <= weight`.
- `DarkLaunchStrategy` : `PonderationStrategy` subclass (dark-launch ratio).
- `ClientFilterStrategy` : param `grantedClients`; true if context key `clientHostName` is in the list (throws if missing).
- `WhiteListStrategy` : `ClientFilterStrategy` alias (allow listed clients).
- `BlackListStrategy` : negation of `ClientFilterStrategy` (block listed clients).
- `ServerFilterStrategy` : param `grantedServers`; checks context `serverHostName` or the local host name (`IOUtil.resolveHostName`).
- `package-info.java`.

## Subfolders
- [el/](el/AGENTS.md) : boolean expression strategy and parser.
- [time/](time/AGENTS.md) : release-date and office-hour strategies.
