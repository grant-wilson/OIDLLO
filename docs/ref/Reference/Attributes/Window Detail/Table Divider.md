# Table Divider

## Notation

```omnis
[$root.$libs.LIBRARYNAME.]$windows.WINDOWNAME.$objs.TABLENAME.$vertdividers.DIVIDER.Attribute
```

A table divider is a grid line within the header or row section of a table object. `$vertdividers` and `$horzdividers` are the groups of vertical and horizontal dividers, respectively. The attributes that return a measurement are in pixels.

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$ident` | NO | Returns the divider number within the group of dividers |
| `$table` | NO | Returns the table object containing the divider |
| `$vertical` | NO | Returns true for a vertical divider |
| `$rowonly` | YES | Returns true for a vertical divider for the row section only |
| `$posn` | YES | Returns the position of the divider; for a vertical divider, this is measured from the left edge of the table; for a horizontal divider, this is measured from the top of the section containing the divider |
| `$linestyle` | YES | Returns the linestyle of the divider |
| `$forecolor` | YES | Returns the color of the divider: number between 1 and 16 corresponding to the color table entry or one of the color constants |