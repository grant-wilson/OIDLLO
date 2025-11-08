Table Detail

Notation

[$root.$libs.LIBRARYNAME.]$windows.WINDOWNAME.
$objs.TABLENAME.Attribute

Attribute

a table (window format object) attribute

Tables are window details treated like a window within a window.  Tables have detail objects that belong to
the table and not to the associated window.

You can modify the attributes of a table, but you must re-create an open table after each change, so the
visual effect is poor. The attributes that return a measurement are in pixels.

Objects and background objects within a table detail do not appear within the $objs and $bobjs groups of the
window format but are in a series of groups belonging to the table object ($tabhobjs, etc.) instead. Objects
within a table are created by using $add() with one of these groups.

The position of an object passed to $add() or returned by $left and $top is relative to the top left hand corner
of the table section (header, column header or row) that contains the object. Creating a table detail does not
move the objects underneath the table into the table.

Attribute
$enterable
$extendable
$fixedcolumn
$tableheader

Can assign Description

NO
NO
NO
NO

true for enterable tables
true for auto extendable tables
true for fixed left column tables
true for tables with a table heading

$colheader
$rowsection
$tabhobjs
$tabcobjs
$tabrobjs
$tabhbobjs
$tabcbobjs
$tabrbobjs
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
NO
NO
NO
NO
YES
YES
YES
YES
YES
YES

true for tables with a column heading
true for tables with a row section
group of table heading objects
group of table column heading objects
group of table row objects
group of table heading background objects
group of table column heading background objects
group of table row background objects
group of vertical dividers for the table
group of horizontal dividers for the table
line style for the table heading section line
line style for the table column heading section line
line style for the table row section line
height for the table heading section
height for the table column heading section
height for the table row section

