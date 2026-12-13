# dragon-rider-herald-hall/src/main/java/org/dragonrider/heraldhall/ansi

- `AnsiTerminal` : static helpers `setup`, `foreGroundColor`, `textAttribute`, `print` (OS-aware), `white/yellow/red/cyan/green`, `logInfo/logWarn/logError` (timestamped).
- `AnsiConstants` : escape sequence parts (`PREFIX="\033["`, `SEPARATOR`, `POSTFIX="m"`).
- `AnsiForegroundColor`, `AnsiBackGroundColor`, `AnsiTextAttribute` : enums with ANSI codes (`getCode()`).
- `package-info.java` : package doc.
