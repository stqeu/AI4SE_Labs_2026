# dragon-rider-web/src/main/resources/static/js

JavaScript for the Thymeleaf console (served as `/static/js/...`).

## Files
- `dragon-rider.js` : console logic (~580 lines): message display, enable/disable/toggle feature calls, `confirmBeforeDeleteFeature`, show/hide custom properties and permissions, modal helpers. Several function names contain a hyphen (e.g. `dragon-rider_enable`), which is not a valid JS identifier as written.
- `dragon-rider-client.js` : small prototype `DragonRiderClient(apiUrl, apiKey)` / `DragonRiderClientFille` (stub `generalInfos`).
- `base.js` : jQuery snippet adding `subnavbar-open-right` class to sub-navbar items.
- Third-party (do not edit): `bootstrap.js`, `bootstrap-datetimepicker.min.js`, `jquery.dataTables.min.js`.

## Subfolders
- [jqplot/](jqplot/AGENTS.md) : jqPlot charting library (feature usage / time series graphs).
- [jquery/](jquery/AGENTS.md) : jQuery versions.
