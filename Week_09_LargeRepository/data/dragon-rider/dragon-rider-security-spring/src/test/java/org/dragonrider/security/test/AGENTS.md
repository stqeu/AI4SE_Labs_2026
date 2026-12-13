# dragon-rider-security-spring/src/test/java/org/dragonrider/security/test

- `FlipSecurityTests` : sets a `UsernamePasswordAuthenticationToken` in the SecurityContext, checks feature access by role (`testIsAuthenticatedAndAuthorized`).
- `FlipSecurityTests2` : same scenario with Spring context `classpath:*applicationContext-dragonrider-security.xml`.
