# $root Attributes

## Notation

```omnis
[$root.]Attribute
```

Where:
- `Attribute` - a root object attribute

## Description

The `$root` object is the object at the base of the entire tree of objects. The root object contains all other objects, and every complete dot notation expression includes `$root` (see the standard attributes `$fullname` and `$canomit`).

The order of the attributes that have `$canomit` set to true is important, since this determines the precedence of ambiguous notation. For example, `$lvars` comes before `$fvars`, so local variables are found in preference to format variables.

## Attributes

The `$root` object has all the standard attributes together with the following attributes:

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$hashvars` | NO | Group of hash variables |
| `$hashvardefs` | NO | Group of hash variable definitions |
| `$lvars` | NO | Group of local variables for the procedure |
| `$fvars` | NO | Group of format variables |
| `$libvars` | NO | Group of library variables |
| `$constants` | NO | Group of constants; `$constants.$makelist($ref.$name,$ref.$desc)` creates a list of constant names and descriptions |
| `$libs` | NO | Group of open library files |
| `$datas` | NO | Group of open data files |
| `$winds` | NO | Group of open windows |
| `$prefs` | NO | Preference objects |
| `$modes` | NO | Current Omnis modes |
| `$cproc` | NO | Current executing procedure |
| `$cobj` | NO | Current format object |
| `$cformat` | NO | Current format |
| `$clib` | NO | Current library |
| `$cdata` | YES | Current open data file |
| `$cwind` | NO | Current open window |
| `$topwind` | NO | Topmost open window |
| `$dlib` | YES | Design library |