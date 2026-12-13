# dragon-rider-web/src/main/java/org/dragonrider/web/console

Helpers for console rendering that are not wired into `DragonRiderServlet` (it uses `thymeleaf.CustomMessageResolver`).

## Files
- `CustomMessageResolver` : Thymeleaf `IMessageResolver`; loads `dragonrider-messages.properties` from the classpath as default plus `dragonrider-messages_<lang>.properties` per locale (cached in `messages` map); `resolveMessage`, `createAbsentMessageRepresentation`. Near-duplicate of `thymeleaf.CustomMessageResolver`.
- `ImageProvider` : singleton (`getInstance()`) caching images from `static/img/<name>.<type>` as base64; `addImageToContext(WebContext, name, ImageType)`; enum `ImageType { png, jpg, jpeg }`.

## Subfolders
- None.
