# Table Detail

## Notation

```omnis
[$root.$libs.LIBRARYNAME.]$windows.WINDOWNAME.$objs.TABLENAME.Attribute
```

## Description

A table (window format object) attribute.

Tables are window details treated like a window within a window. Tables have detail objects that belong to the table and not to the associated window.

You can modify the attributes of a table, but you must re-create an open table after each change, so the visual effect is poor. The attributes that return a measurement are in pixels.

Objects and background objects within a table detail do not appear within the `$objs` and `$bobjs` groups of the window format but are in a series of groups belonging to the table object (`$tabhobjs`, etc.) instead. Objects within a table are created by using `$add()` with one of these groups.

The position of an object passed to `$add()` or returned by `$left` and `$top` is relative to the top left hand corner of the table section (header, column header or row) that contains the object. Creating a table detail does not move the objects underneath the table into the table.

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$enterable` | NO | true for enterable tables |
| `$extendable` | NO | true for auto extendable tables |
| `$fixedcolumn` | NO | true for fixed left column tables |
| `$tableheader` | NO | true for tables with a table heading |
| `$colheader` | NO | true for tables with a column heading |
| `$rowsection` | NO | true for tables with a row section |
| `$tabhobjs` | NO | group of table heading objects |
| `$tabcobjs` | NO | group of table column heading objects |
| `$tabrobjs` | NO | group of table row objects |
| `$tabhbobjs` | NO | group of table heading background objects |
| `$tabcbobjs` | NO | group of table column heading background objects |
| `$tabrbobjs` | NO | group of table row background objects |
| `$vertdividers` | NO | group of vertical dividers for the table |
| `$horzdividers` | NO | group of horizontal dividers for the table |
| `$tabhlinestyle` | YES | line style for the table heading section line |
| `$tabclinestyle` | YES | line style for the table column heading section line |
| `$tabrlinestyle` | YES | line style for the table row section line |
| `$tabhheight` | YES | height for the table heading section |
| `$tabcheight` | YES | height for the table column heading section |
| `$tabrheight` | YES | height for the table row section |