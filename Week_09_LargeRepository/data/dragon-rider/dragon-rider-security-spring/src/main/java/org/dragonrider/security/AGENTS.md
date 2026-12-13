# dragon-rider-security-spring/src/main/java/org/dragonrider/security

- `SpringSecurityAuthorisationManager` : extends `AbstractAuthorizationManager`; `getCurrentUserPermissions()` returns granted authorities of the non-anonymous `Authentication`; `listAllPermissions()` delegates to it; `getCurrentUserName()` returns `auth.getName()` or `"anonymous"`.
- `package-info.java` : package doc.
