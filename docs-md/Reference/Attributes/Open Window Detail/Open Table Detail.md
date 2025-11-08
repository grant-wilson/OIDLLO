Open Table Detail

Notation

[$root.]$winds.WINDOWNAME.$objs.TABLENAME.Attribute

Attribute

an open table (open window detail) attribute

An open table detail is a special type of table detail in that it contains open window details, the fields placed
in the table. The open table has all the attributes of a window detail plus the attributes for table details.
Changes made to the open table cause Omnis to rebuild the table in memory; the visual effect is generally
poor. It is not recommended that you use the notation to make changes to tables on open windows.

Objects and background objects within an open table detail do not appear within the $objs and $bobjs
groups of the window format but are in a series of groups belonging to the table object ($tabhobjs, etc.)
instead. Objects within a table are created by using $add() with one of these groups.

The position of an object you pass to $add() or that $left and $top return to you is relative to the top left
hand corner of the table section (header, column header or row) that contains the object. Creating a table
object does not move the objects underneath the table into the table.

Attribute
$enterable
$extendable
$fixedcolumn
$tableheader
$colheader
$rowsection

Can assign Description

YES
YES
YES
YES
YES
YES

true for enterable tables
true for auto extendable tables
true for fixed left column tables
true for tables with a table heading
true for tables with a column heading
true for tables with a row section

$tabhobjs
$tabcobjs
$tabrobjs
$tabhbobjs
$tabcbobjs
$tabrbobjs
$exceptions
$clearexceptions

$vertdividers
$horzdividers
$tabhlinestyle
$tabclinestyle
$tabrlinestyle
$tabhheight
$tabcheight
$tabrheight

NO
NO
NO
NO
NO
NO
YES
YES

NO
NO
YES
YES
YES
YES
YES
YES

group of table heading objects
group of table column heading objects
group of table row objects
group of table heading background objects
group of table column heading background objects
group of table row background objects
exception list containing the row based attributes of a table
clears the row based attribute exceptions for all the rows in a table, unless
the row number is specified as $clearexceptions(row-number)
group of vertical dividers for the tables
group of horizontal dividers for the tables
line style for the table heading section line
line style for the table column heading section line
line style for the table row section line
height for the table heading section
height for the table column heading section
height for the table row section

