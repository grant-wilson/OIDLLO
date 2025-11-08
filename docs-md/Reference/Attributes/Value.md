Value

Notation

[$root.$hashvars.]#1.Attribute

Attribute

a value attribute, #1 for example

A value is the current value of a file format field, hash variable, library, format, or local variable. The string
[notation.]FIELDNAME.Attribute is valid for any field name or variable.

Attribute
$type

$subtype

$sublen
$obj

Can assign Description

NO

NO

NO
NO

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
object containing the object (may be empty)

