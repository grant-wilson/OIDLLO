$canomit and $canassign

There are two standard method attributes that you can use to determine what you can put into dot notation
expressions.

Notation strings are often long but can be shortened by omitting certain intermediate items. The $canomit
method for the intermediate item returns true if you can leave the attribute out of an expression.
$root.$clib.$canomit

This expression returns kTrue, telling you that you can leave out the root object and the current library.
$root.$clib.$windows.MyWindow.$head.$closebox

This expression refers to the close box on the window MyWindow in the current library
$windows.MyWindow.$head.$closebox

This expression has the identical result.

$canomit is true only for the following eleven items:

$root
$constants
$clib
$hashvars
$libs
$libvars
$datas
$fvars
$files
$lvars
$vals

The $canassign attribute tells you whether you can use the $assign method to assign a value to an object.
For example, $assign(window format object) copies the object. Therefore, $canassign for window format
objects is set to true. The $canassign status for each attribute is shown below.

