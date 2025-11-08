$root attributes
Notation

[$root.]Attribute

Attribute

a root object attribute

The $root object is the object at the base of the entire tree of objects. The root object thus contains all other
objects, and every complete dot notation expression includes $root (see the standard attributes $fullname
and $canomit). The order of the attributes that have $canomit set to true is important, since this determines
the precedence of ambiguous notation. For example, $lvars comes before $fvars, so local variables are found
in preference to format variables. $root has all the standard attributes together with the following attributes:

Attribute
$hashvars
$hashvardefs
$lvars
$fvars
$libvars
$constants

$libs
$datas
$winds
$prefs
$modes

Can assign Description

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
NO

group of hash variables
group of hash variable definitions
group of local variables for the procedure
group of format variables
group of library variables
group of constants; $constants.$makelist($ref.$name,$ref.$desc) creates a
list of constant names and descriptions
group of open library files
group of open data files
group of open windows
preference objects
current Omnis modes

$cproc
$cobj
$cformat
$clib
$cdata
$cwind
$topwind
$dlib

NO
NO
NO
NO
YES
NO
NO
YES

current executing procedure
current format object
current format
current library
current open data file
current open window
topmost open window
design library

