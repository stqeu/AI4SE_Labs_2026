# dragon-rider-test/src/main/resources

Resources packaged in the test-support jar, available on consumers' test classpath.

## Files
- `test-dragon-rider-features.xml` : shared dataset; features `AwesomeFeature`, `first` (role USER),
  group `GRP0` (`second`), group `GRP1` (`forth`, `third`, both ExpressionFlipStrategy); custom properties on `first`
  (ppint, ppdouble, ppboolean, ppstring, ppListInt, myLogLevel, digitValue, regionIdentifier) and a top-level `<properties>` block (a..l).
  Matches constants in `TestsDragonRiderConstants`.
- `logback.xml` : console appender; org.springframework=ERROR, org.dragon-rider=WARN, root WARN.
- `logback-test.xml` : console appender; org.springframework=WARN, org.dragon-rider=WARN, root ERROR.

## Subfolders
None.
