Table Divider

Notation

[$root.$libs.LIBRARYNAME.]$windows.WINDOWNAME.
$objs.TABLENAME.$vertdividers.DIVIDER.Attribute

Attribute

a table divider attribute, within the vertical dividers group for example

A table divider is a grid line within the header or row section of a table object. $vertdividers and
$horzdividers are the groups of vertical and horizontal dividers, respectively. The attributes that return a
measurement are in pixels.

Attribute
$ident
$table
$vertical
$rowonly
$posn

$linestyle
$forecolor

Can assign Description

NO
NO
NO
YES
YES

YES
YES

returns the divider number within the group of dividers
returns the table object containing the divider
returns true for a vertical divider
returns true for a vertical divider for the row section only
returns the position of the divider; for a vertical divider, this is measured
from the left edge of the table; for a horizontal divider, this is measured
from the top of the section containing the divider
returns the linestyle of the divider
returns the color of the divider: number between 1 and 16 corresponding to
the color table entry or one of the color constants

