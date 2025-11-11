To build a list, say, of all the constants in Omnis, and display them in a window:

Calculate Constant_List as

$constants.$makelist($ref.$name,$ref+0,$ref.$desc)

Field menu command:  Open Value Window { Constant_List }

List Notation and Exceptions in Tables
You can use the list notation expression syntax to set exceptions to individual cells in a table.  For example,
if you want to set the foreground color for a particular cell,

Calcuate table1.$tabrobjs(field1, row1).$forecolor as 10

sets the foreground color of the first field in the table to color 10.  You can set all the rows to some other
color, but this cell will remain color 10.  You can clear one row’s exceptions:

Calculate table1.$tabrobjs.field1.$clearexceptions(row1)

This returns all the fields in that row to their standard attributes.  Without the parameter, the expression
would clear all exceptions for field1 in the table:

Calculate #1 as table1.$tabrobjs.field1.$clearexceptions

Putting the $clearexceptions method on the $tabrobjs attribute clears all of the exceptions in the table:

