# Variable or Field

## Notation

```omnis
[$root.$libs.LIBRARYNAME.$files.]FILENAME.$objs.OBJNAME.Attribute
```

A file format field attribute.

```omnis
[$root.]$libvars.OBJNAME.Attribute
```

A library variable attribute.

## Overview

Variables can be local, format, library, or parameter variables. Fields and variable definitions have the same attributes except that you cannot index variable definitions. `$parmno` only applies to local variables.

To insert a new field or variable, use `$add(name,type,subtype,length)`.

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$name` | YES | Name of the field or variable |
| `$desc` | YES | Description of the field or variable |
| `$ident` | NO | Unique numeric identifier of the field or variable within its group |
| `$objtype` | YES | Field or variable type; this is a constant: `kCharacter`, `kInteger`, `kNumber`, `kDate`, `kBoolean`, `kSequence`, `kPicture`, `kList`, `kBinary`, `kItemref`, or `kFieldname` |
| `$objsubtype` | YES | Field or variable subtype; this is a constant and depends on `$objtype`<br>â€¢ For character fields: `kSimplechar` or `kNatchar`<br>â€¢ For integer fields: `kLongint` or `kShortint`<br>â€¢ For number fields: `kFloatdp`, `k0dp`, `k1dp`, `k2dp`, `k3dp`, `k4dp`, `k5dp`, `k6dp`, `k8dp`, `k10dp`, `k12dp`, or `k14dp`<br>â€¢ For date fields: `kDate1900`, `kDate1980`, `kDate2000`, `kTime`, or `kDatetime`<br>â€¢ For other types: `0` (`kFalse`) is returned |
| `$objsublen` | YES | Length of a field or variable of type character |
| `$objinitval` | YES | Initial value for the local, format, or library variable; for example, `$clib.$libvardefs.LIB1.$objinitval` returns the initial value for the library variable `LIB1` |
| `$initnull` | YES | True if the field is initially null |
| `$nonull` | YES | True if nulls are not allowed for the field |
| `$parmno` | NO | Parameter number for local variables which are parameters (local variables only) |
| `$isindexed` | YES | True if at least one index exists for the field |
| `$truncated` | NO | True for binary fields if data is truncated |
| `$readbinary` | NO | `$readbinary(offset,length)` reads part of a field's binary data from disk into the field |
| `$writebinary` | NO | `$writebinary(offset,islast)` writes a field's binary data to disk only replacing the specified part of that field's data on disk |
| `$datadisklen` | NO | Returns the size of the data stored on disk |
| `$datafieldlen` | NO | Returns the size of the data stored in a field in memory; for example, a Short number (0..255) field type returns `1` as its length |