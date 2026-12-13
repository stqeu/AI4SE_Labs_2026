# dragon-rider-core/src/main/java/org/dragonrider/property/multi

Abstract bases for multi-valued properties (value is a collection, serialized as a delimited string).

- `AbstractPropertyMultiValued<T, C extends Collection<T>>` : `Property<C>` that also implements `Collection<T>`; list delimiter (`getListDelimiter/setListDelimiter`), `fromString`, `add`, `addAll`, collection delegation.
- `AbstractPropertyList<T>` : list flavour, implements `List<T>` (`get`, `set`, `indexOf`, `subList`, ...).
- `AbstractPropertySet<T>` : set flavour, implements `Set<T>`.
- `AbstractPropertyMap<T, M>` : `Property<M>` implementing `Map<String, T>` (delegates `get`, `containsKey`, `keySet`, ...).
- `package-info.java`.

No subfolders.
