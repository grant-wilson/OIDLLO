List

Notation

[$root.$hashvars.]#L1.Attribute

Attribute

a list attribute, #L1 for example

A list is a variable or field that contains multiple values of fields and variables. Omnis allows you to define
and build as many lists of data as memory allows.

You can see and change individual lines within a defined and built list. You can address an element or cell
in a list with the dot notation expression list(col,row), where list is any expression for a list, col is the name
or number of a column, and row is the row number. If Col is a field or variable name, you refer to the
column in the list with that field name; if it is a number expression, you refer to that column number (the
first column of a list is column 1).

A list has all the attributes of a variable together with the following.

Attribute
$linecount
$linemax
$line
$colcount
$cols
$isfixed

Can assign Description

NO
YES
YES
NO
NO
NO

number of lines for the list
maximum number of lines for the list
current line for the list
number of columns for the list
group of list columns
returns true for lists without store long data

