# List

## Notation

```omnis
[$root.$hashvars.]#L1.Attribute
```

## Description

A list is a variable or field that contains multiple values of fields and variables. Omnis allows you to define and build as many lists of data as memory allows.

You can view and modify individual lines within a defined and built list. You can address an element or cell in a list with the dot notation expression `list(col,row)`, where `list` is any expression for a list, `col` is the name or number of a column, and `row` is the row number. If `col` is a field or variable name, you refer to the column in the list with that field name; if it is a number expression, you refer to that column number (the first column of a list is column 1).

## Attributes

A list has all the attributes of a variable together with the following:

| Attribute | Can assign | Description |
|-----------|------------|-------------|
| `$linecount` | NO | Number of lines for the list |
| `$linemax` | YES | Maximum number of lines for the list |
| `$line` | YES | Current line for the list |
| `$colcount` | NO | Number of columns for the list |
| `$cols` | NO | Group of list columns |
| `$isfixed` | NO | Returns true for lists without store long data |