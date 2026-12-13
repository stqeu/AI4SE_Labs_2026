# dragon-rider-rune-ward/src/test/resources

Note: file names here use `dragon-rider`, while test classes reference `dragonrider...` names.

- `applicationContext-dragon-rider-rune-ward-test.xml` : component-scan + `DragonRider` bean (autocreate=true).
- `applicationContext-dragon-rider-placeholder.xml` : namespace tag with `fileName`, `<property-placeholder/>`, `SampleBean` using placeholders.
- `applicationContext-no-annotation.xml` : XML-declared greeting beans and `ff.advisor`.
- `springctx-dragonridertags-1/2/3.xml` : `<dragon-rider>` tag variants (with fileName; empty; with `authManager` ref).
- `dragon-rider-test.xml` : feature `AwesomeFeature` and typed properties (`pInt`, `today`, `pExo`, ...).
