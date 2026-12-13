# dragon-rider-web/src/main/java/org/dragonrider/web/taglib

JSP tag library to show/hide page content depending on feature state (declared in `resources/META-INF/tags/dragon-rider.tld` as tags `enable` and `disable`).

## Files
- `AbstractFeatureTag` : extends `TagSupport`; attributes `featureid`, `shareHttpSession`, `var`, `scope`; `doStartTag()` gets `DragonRider` from page context attribute `DRAGONRIDER`, evaluates via `eval(...)` (optionally a new `ToggleContext` built from HTTP session, request page context and parameters), exposes result in `var`, returns `EVAL_BODY_INCLUDE` or `SKIP_BODY`; abstract `evalWithExecutionContext`.
- `FeatureTagEnable` : body shown when `dragonrider.check(featureid, ctx)` is true.
- `FeatureTagDisable` : body shown when the feature check is false.
- `package-info.java` : license header only.

## Subfolders
- None.
