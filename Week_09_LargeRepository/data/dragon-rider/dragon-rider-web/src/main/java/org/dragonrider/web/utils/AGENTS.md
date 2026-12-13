# dragon-rider-web/src/main/java/org/dragonrider/web/utils

Static helper classes.

## Files
- `FileUtils` : classpath file loading: `loadFileAsString`, `loadFileAsStringWithBuffer`, `loadFileAsByteArray`, `loadFileAsOutputStream`, `loadAndResizeImage(AsBase64|AsByteArray)`, `getFileExtension`. Used by `StaticResourceController`.
- `WebUtils` : servlet helpers: `getCookie`, `getSessionId`, `getSessionAttribute`, `setSessionAttribute` (used by `AbstractController` for i18n).

## Subfolders
- None.
