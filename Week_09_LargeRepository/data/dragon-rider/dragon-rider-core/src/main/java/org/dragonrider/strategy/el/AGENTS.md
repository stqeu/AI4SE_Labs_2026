# dragon-rider-core/src/main/java/org/dragonrider/strategy/el

Expression-based toggling: a feature is on when a boolean expression over other features' states is true.

- `ExpressionFlipStrategy` : param `expression` (overridable via `ToggleContext`); parses and caches expressions, evaluates against feature states read from the `RelicVault`.
- `ExpressionParser` : static `parseExpression(String)` turning e.g. `(A|B) & !C` into an `ExpressionNode` tree.
- `ExpressionNode` : tree node (operator or leaf value, sub-nodes); `evalue(Map<String,Boolean>)`.
- `ExpressionOperator` : enum OR (`|`), AND (`&`), NOT (`!`); `getChar()`.
- `package-info.java`.

No subfolders.
