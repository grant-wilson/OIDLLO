# Nulls

The `isnull()` function checks whether a field contains a null value. A null value indicates that no value has been entered into a field, and the field definition allows it to be null without being inserted as empty.

## isnull()

**Syntax:**

```omnis
isnull(fieldname)
```

Returns `kTrue` if `fieldname`, a field in the current record, is null. A null value is one where no value has been entered and the field definition is set to "Can be null without Insert as Empty."