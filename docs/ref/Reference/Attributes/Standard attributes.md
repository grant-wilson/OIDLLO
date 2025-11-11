# Standard Attributes

## Notation

```omnis
[notation.]OBJECT.Attribute
```

where `Attribute` is a standard attribute.

All objects have standard attributes. The string `[notation.]OBJECT.Attribute` is valid for any object if the attribute is a standard attribute. For certain objects, certain attributes are not available; you can test for the availability of any attribute with the notation `[notation.]OBJECT.Attribute.$cando`.

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$name` | NO | Name of the object |
| `$desc` | NO | Description of the object |
| `$fullname` | NO | Full notation for the object |
| `$type` | NO | Returns the type of the object as a constant: `kCharacter`, `kInteger`, `kNumber`, `kDate`, `kBoolean`, `kSequence`, `kPicture`, `kList`, `kBinary`, `kItemref`, or `kFieldname` |
| `$subtype` | NO | Returns the subtype of the object as a constant depending on `$type`<br>â€¢ For character fields: `kSimplechar`, or `kNatchar`<br>â€¢ For integer fields: `kLongint`, or `kShortint`<br>â€¢ For number fields: `kFloatdp`, `k0dp`, `k1dp`, `k2dp`, `k3dp`, `k4dp`, `k5dp`, `k6dp`, `k8dp`, `k10dp`, `k12dp`, or `k14dp`<br>â€¢ For date fields: `kDate1900`, `kDate1980`, `kDate2000`, `kTime`, or `kDatetime`<br>â€¢ For other types: `kFalse` is returned |
| `$sublen` | NO | Field length of an object of type character |
| `$minparms` | NO | Minimum number of parameters when you call the object as a method |
| `$maxparms` | NO | Maximum number of parameters when you call the object as a method |
| `$assign` | NO | `$assign(value)` assigns the value to the object |
| `$canassign` | NO | True if `$assign` works for the object, that is, you can change the object's value |
| `$cando` | NO | True if the attribute is a valid attribute for the object |
| `$ref` | NO | Reference to the object |
| `$attcount` | NO | Number of attributes belonging to the object |
| `$att` | NO | `$att(n)` returns the nth attribute for the object |
| `$canomit` | NO | True if you can omit this attribute from a dot notation expression. The attributes with `$canomit` set to true are: `$root`, `$clib`, `$libs`, `$datas`, `$constants`, `$hashvars`, `$libvars`, `$fvars`, `$lvars`, `$vals`, and `$files` |
| `$chaincount` | NO | Number of objects in the reference chain for a reference variable |
| `$chain` | NO | `$chain(n)` returns the nth object in the reference chain for a reference variable |
| `$proc` | NO | Procedure containing the object (may be empty) |
| `$obj` | NO | Object containing the object (may be empty) |
| `$format` | NO | Format containing the object (may be empty) |
| `$lib` | NO | Library containing the object (may be empty) |
| `$data` | NO | Open data file containing the object (may be empty) |
| `$wind` | NO | Open window containing the object (may be empty) |
| `$group` | NO | Group containing the object |
| `$ident` | NO | Unique numeric identifier of the object within its group |