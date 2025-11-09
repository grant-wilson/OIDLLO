# Value

**Notation**

```omnis
[$root.$hashvars.]#1.Attribute
```

A value is the current value of a file format field, hash variable, library, format, or local variable. The string `[notation.]FIELDNAME.Attribute` is valid for any field name or variable.

## Attributes

| Attribute | Can assign | Description |
|-----------|------------|-------------|
| `$type` | NO | Returns the type of the object as a constant: `kCharacter`, `kInteger`, `kNumber`, `kDate`, `kBoolean`, `kSequence`, `kPicture`, `kList`, `kBinary`, `kItemref`, or `kFieldname` |
| `$subtype` | NO | Returns the subtype of the object as a constant depending on `$type`:<br>â€¢ For character fields: `kSimplechar` or `kNatchar`<br>â€¢ For integer fields: `kLongint` or `kShortint`<br>â€¢ For number fields: `kFloatdp`, `k0dp`, `k1dp`, `k2dp`, `k3dp`, `k4dp`, `k5dp`, `k6dp`, `k8dp`, `k10dp`, `k12dp`, or `k14dp`<br>â€¢ For date fields: `kDate1900`, `kDate1980`, `kDate2000`, `kTime`, or `kDatetime`<br>â€¢ For other types: `kFalse` is returned |
| `$sublen` | NO | Field length of an object of type character |
| `$obj` | NO | Object containing the object (may be empty) |