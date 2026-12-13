# dragon-rider-core/src/test/java/org/dragonrider/lab

Experimental prototype classes kept in test sources; they contain no `@Test` methods.

- `ConditionalProperty<T>` : abstract `Property<T>` whose value can be computed via a `PropertyEvaluationStrategy` and a `PropertyExecutionContext` (`getValue(pec)`).
- `PropertyEvaluationStrategy<T>` : interface for evaluating a conditional property.
- `PropertyExecutionContext` : key/value context (same API style as `ToggleContext`).
- `PropertyFeature` : `Property<Feature>` embedding a feature (JSON form) into a property.
- `RelicVaultOverPropertyStore` : `AbstractRelicVault` that stores features as JSON properties in a `PropertyStore`.

No subfolders.
