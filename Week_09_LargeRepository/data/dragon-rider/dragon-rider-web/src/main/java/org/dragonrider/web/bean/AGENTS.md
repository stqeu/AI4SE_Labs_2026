# dragon-rider-web/src/main/java/org/dragonrider/web/bean

Constants and simple beans used by the console controllers and templates.

## Files
- `WebConstants` : non-instantiable holder of ~110 `public static final` constants: view names (`VIEW_DEFAULT`="home", `VIEW_STATIC`, `VIEW_API`, `VIEW_404`, `VIEW_AUDIT`, `VIEW_FEATURE_USAGE`, `VIEW_TIME_SERIES`), request params (`OPERATION`, `FEATID`, `NAME`, `START_DATE`, `END_DATE`, `LANG`...), operation codes (`OP_ENABLE`, `OP_CREATE_FEATURE`, `OP_EXPORT`, `OP_CLEAR_CACHE`...), graph ids, servlet params (`SERVLETPARAM_RUNEPROVIDER`="runeprovider", `SERVLETPARAM_CSS`="customCSS"), context attribute `DRAGONRIDER_SESSIONATTRIBUTE_NAME`="DRAGONRIDER", roles `DRAGONRIDER_CONSOLE_READ/WRITE/ADMIN`.
- `HomeBean` : `Serializable` bean for the home page; `HomeBean(DragonRider)` fills uptime, version, store/property store/security/monitoring/caching descriptions and counters (`nbFeature`, `nbProperties`, `nbGroup`, `nbEvents`).
- `Interval` : start/end time pair (`startTime`, `endTime`).

## Subfolders
- None.
