Standard attributes

Notation

[notation.]OBJECT.Attribute

Attribute

a standard attribute

All objects have Standard attributes. The string [notation.]OBJECT.Attribute is valid for any object if the
attribute is a standard attribute. For certain objects, certain attributes are not available; you can test for the
availability of any attribute with the notation [notation.]OBJECT.Attribute.$cando.

Can assign Description

Attribute
$name
$desc
$fullname
$type

$subtype

$sublen

NO

NO
NO
NO
NO

NO

name of the object
description of the object
full notation for the object
returns the type of the object as a constant: kCharacter, kInteger, kNumber,
kDate, kBoolean, kSequence, kPicture, kList, kBinary, kItemref, or
kFieldname
returns the subtype of the object as a constant depending on $type
For character fields: kSimplechar, or kNatchar
For integer fields: kLongint, or kShortint
For number fields: kFloatdp, k0dp,k1dp, k2dp, k3dp, k4dp, k5dp, k6dp,
k8dp, k10dp, k12dp, or k14dp
For date fields: kDate1900, kDate1980, kDate2000, kTime, or kDatetime
For other types: kFalse is returned
field length of an object of type character

$minparms
$maxparms
$assign
$canassign
$cando
$ref
$attcount
$att
$canomit

$chaincount
$chain

$proc
$obj
$format
$lib
$data
$wind
$group
$ident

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

NO
NO
NO
NO
NO
NO
NO
NO

minimum number of parameters when you call the object as a method
maximum number of parameters when you call the object as a method
$assign(value) assigns the value to the object
true if $assign works for the object, that is, you can change the object's value
true if the attribute is a valid attribute for the object
reference to the object
number of attributes belonging to the object
$att(n) returns the nth attribute for the object
true if you can omit this attribute from a dot notation expression. The
attributes with $canomit set to true are: $root, $clib, $libs, $datas,
$constants, $hashvars, $libvars, $fvars, $lvars, $vals, and $files
number of objects in the reference chain for a reference variable
$chain(n) returns the nth object in the reference chain for a reference
variable
procedure containing the object (may be empty)
object containing the object (may be empty)
format containing the object (may be empty)
library containing the object (may be empty)
open data file containing the object (may be empty)
open window containing the object (may be empty)
group containing the object
unique numeric identifier of the object within its group

