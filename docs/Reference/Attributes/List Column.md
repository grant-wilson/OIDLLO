# List Column

## Notation

```omnis
[$root.$hashvars.]#L1.$cols.COLUMNNAME.Attribute
```

A list column attribute represents a column within a list, such as `#L1`. A list column is a field or variable defined as part of the list. To add a new column to a list, use the notation `LISTNAME.$cols.$add('FieldName')`.

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$fieldname` | YES | Field or variable name of the list column |
| `$coltype` | NO | Returns the column field or variable type as a constant: `kCharacter`, `kInteger`, `kNumber`, `kDate`, `kBoolean`, `kSequence`, `kPicture`, `kList`, `kBinary`, `kItemref`, or `kFieldname` |
| `$colsubtype` | NO | Returns the column field or variable subtype as a constant depending on `$coltype`<br>â€¢ For character fields: `kSimplechar` or `kNatchar`<br>â€¢ For integer fields: `kLongint` or `kShortint`<br>â€¢ For number fields: `kFloatdp`, `k0dp`, `k1dp`, `k2dp`, `k3dp`, `k4dp`, `k5dp`, `k6dp`, `k8dp`, `k10dp`, `k12dp`, or `k14dp`<br>â€¢ For date fields: `kDate1900`, `kDate1980`, `kDate2000`, `kTime`, or `kDatetime`<br>â€¢ For other types: `0` (`kFalse`) is returned |
| `$colsublen` | NO | Field length of a list column of type character |