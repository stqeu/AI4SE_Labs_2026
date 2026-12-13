# dragon-rider-herald-hall/src/test/java/org/dragonrider/heraldhall

- `AbstractCommandLineTest` : base class; creates processor with `dragonrider-heraldhall-config.xml`, captures stdout.
- `TestNotConnected` : commands before connect (help, list, ls, invalid, connect to unknown env).
- `TestConnected` : connect and connected commands; uses a dummy AuthorizationsManager.
- `AnsiTerminalTest` : ANSI helpers and `OSUtil`.
- `ParserTest` : commons-cli parsing.
