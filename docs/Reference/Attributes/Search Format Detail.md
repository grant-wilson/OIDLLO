# Search Format Detail

## Notation

```omnis
[$root.$libs.LIBRARYNAME.]$searches.SEARCHNAME.$objs.OBJNAME.Attribute
```

## Description

A search format object attribute allows you to define and manipulate search criteria for data selection. You can use search formats to select certain records for data manipulation or printing when querying Omnis data. 

A search format detail is a search line you define as part of an Omnis search format. A search line can contain a field, comparison, calculation, or logical operator set by `$linetype`. The notation `$add(type,fieldname,text)` inserts a new search line in the format.

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$linetype` | YES | Search line type: `kSLgte` (greater than or equal to), `kSLlte` (less than or equal to), `kSLeq` (equal to), `kSLneq` (not equal to), `kSLcon` (contains), `kSLbeg` (begins with), `kSLand`, `kSLor`, or `kSLcalc` |
| `$fieldname` | YES | Field name of the object |
| `$text` | YES | Text or calculation stored with the object |