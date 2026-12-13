# dragon-rider-core/src/main/java/org/dragonrider/web

Framework-neutral beans and constants shared by the web console and REST API modules (dragon-rider-web, dragon-rider-webapi*).

- `ApiConfig` : implements `RuneProvider`; holds the `DragonRider` instance, users/passwords, API keys, permissions, host/port/webContext, flags authenticate/autorize/log/documentation;
  `createUser`, `createApiKey`, `getContextPath()` (`http://host:port/webContext/api`).
- `ApiConfigBuilder` : fluent builder for `ApiConfig` (`withAuthentication`, `withAutorization`, `withDocumentation`, `addApiKey`, `addUser`, `host`, `port`, `webContext`, `build()`).
- `DragonRiderWebConstants` : REST constants (param names such as `uid`, operations `enable`, `disable`, `check`, `grantrole`, ...).
- `RuneProvider` : interface `getDragonRider()` used by the embedded console to obtain the instance.
- `package-info.java`.

No subfolders.
