# dragon-rider-web/src/main/resources/views

Thymeleaf 3 templates of the admin console, resolved by `DragonRiderServlet` with prefix `views/view-` and suffix `.html` (view name `features` -> `view-features.html`).

## Page templates (controller)
- `view-home.html` (`HomeController`) : dashboard; includes import, clear-cache and create-schema modals.
- `view-features.html` (`FeaturesController`) : feature table; includes copy/create/delete/edit/rename/toggle modals.
- `view-properties.html` (`PropertiesController`) : property table; includes property modals.
- `view-audit.html` (`AuditController`), `view-featureUsage.html` (`FeatureUsageController`), `view-timeSeries.html` (`TimeSeriesController`) : monitoring pages with date-range forms.
- `view-settings.html` (`SettingsController`), `view-infos.html` (`InfosController`), `view-404.html` (`NotFoundController`).

## Fragments (included via `th:include`)
- `view-header.html` : fragment `head` (CSS/JS includes).
- `view-navbar.html` : `navbar` and sub-navbars (`subnavbar`, `subnavbarfeatures`, `subnavbarproperties`, `subnavbarsupervision`, `subnavbaraudit`, `subnavbartimeseries`, `subnavbarback`).
- `view-messages.html` : `messagebar` (shows `msgType`/`msgInfo`).
- `view-modal-features.html` : `modal-import`, `modal-edit`, `modal-create`, `modal-deleteFeature`, `modal-toggle`, `modal-rename`, `modal-copy`.
- `view-modal-properties.html` : `modal-createProperty`, `modal-deleteProperty`, `modal-updateProperty`, `modal-rename`, `modal-copy`.
- `view-modal-home.html` : `modal-createSchema`, `modal-clearCache`.

## Subfolders
- None.
