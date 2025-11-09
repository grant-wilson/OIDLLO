# Open Table Detail

## Notation

```omnis
[$root.]$winds.WINDOWNAME.$objs.TABLENAME.Attribute
```

## Description

An open table detail is a special type of table detail that contains open window detailsâ€”the fields placed in the table. The open table has all the attributes of a window detail plus the attributes specific to table details.

Changes made to the open table cause Omnis to rebuild the table in memory; the visual effect is generally poor. It is not recommended that you use notation to make changes to tables on open windows.

## Object Hierarchy

Objects and background objects within an open table detail do not appear within the `$objs` and `$bobjs` groups of the window format. Instead, they are organized in a series of groups belonging to the table object (`$tabhobjs`, etc.). Objects within a table are created by using `$add()` with one of these groups.

The position of an object you pass to `$add()` or that `$left` and `$top` return to you is relative to the top left hand corner of the table section (header, column header, or row) that contains the object. Creating a table object does not move the objects underneath the table into the table.

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$enterable` | YES | True for enterable tables |
| `$extendable` | YES | True for auto extendable tables |
| `$fixedcolumn` | YES | True for fixed left column tables |
| `$tableheader` | YES | True for tables with a table heading |
| `$colheader` | YES | True for tables with a column heading |
| `$rowsection` | YES | True for tables with a row section |
| `$tabhobjs` | NO | Group of table heading objects |
| `$tabcobjs` | NO | Group of table column heading objects |
| `$tabrobjs` | NO | Group of table row objects |
| `$tabhbobjs` | NO | Group of table heading background objects |
| `$tabcbobjs` | NO | Group of table column heading background objects |
| `$tabrbobjs` | NO | Group of table row background objects |
| `$exceptions` | YES | Exception list containing the row based attributes of a table |
| `$clearexceptions` | YES | Clears the row based attribute exceptions for all the rows in a table, unless the row number is specified as `$clearexceptions(row-number)` |
| `$vertdividers` | NO | Group of vertical dividers for the tables |
| `$horzdividers` | NO | Group of horizontal dividers for the tables |
| `$tabhlinestyle` | YES | Line style for the table heading section line |
| `$tabclinestyle` | YES | Line style for the table column heading section line |
| `$tabrlinestyle` | YES | Line style for the table row section line |
| `$tabhheight` | YES | Height for the table heading section |
| `$tabcheight` | YES | Height for the table column heading section |
| `$tabrheight` | YES | Height for the table row section |