Procedure

Notation

[$root.$libs.LIBRARYNAME.]$menus.MENUNAME.
$procs.PROCEDURENAME.Attribute

Attribute

a procedure attribute

A procedure is a series of Omnis commands that performs a specific task when you execute it.  You define
procedures as part of a menu or window object and execute them when you select a menu item or activate a
field or control procedure.

$proctext and $assign are not available for procedures belonging to protected format objects; $proctext
returns an empty string in this case. You cannot copy a procedure using the dot notation.

Attribute
$name
$proctext
$lvars
$lvardefs

Can assign Description

YES
YES
NO
NO

name of the procedure
procedure commands in text form
group of local variables for the procedure
group of local variable definitions for the procedure

