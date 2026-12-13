# dragon-rider-core/src/main/java/org/dragonrider/security

Authorization abstraction used by `DragonRider.isAllowed(Feature)` (feature permissions vs. current user).

- `AuthorizationsManager` : interface; `getCurrentUserName()`, `getCurrentUserPermissions()`, `listAllPermissions()`, `toJson()`.
- `AbstractAuthorizationManager` : base implementing `toString()`/`toJson()`.
- `package-info.java`.

Concrete managers live in other modules (e.g. dragon-rider-security-spring). No subfolders.
