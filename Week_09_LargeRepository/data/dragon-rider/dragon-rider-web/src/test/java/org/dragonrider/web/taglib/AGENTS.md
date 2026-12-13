# dragon-rider-web/src/test/java/org/dragonrider/web/taglib

Unit tests for the JSP taglib (JUnit 4, Mockito, Spring `MockPageContext`).

## Files
- `FeatureTagEnableTest` : spies a `DragonRider` with feature `my-awesome-feature` stored under `DRAGONRIDER` in the page context; checks `doStartTag()` returns `EVAL_BODY_INCLUDE`, uses the current `ToggleContext` when `shareHttpSession=false`, and builds a new local context (containing `LOCALE`) when `shareHttpSession=true`.

## Subfolders
- None.
