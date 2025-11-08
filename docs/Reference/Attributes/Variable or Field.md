Variable or Field

Notation

[$root.$libs.LIBRARYNAME.$files.]
FILENAME.$objs.OBJNAME.Attribute

Attribute

a file format field attribute

Notation

[$root.]$libvars.OBJNAME.Attribute

Attribute

a library variable attribute, for example

Variables can be local, format, library, or parameter variables. Fields and variable definitions have the same
attributes except that you cannot index variable definitions. $parmno only applies to local variables.

To insert a new field or variable, use $add(name,type,subtype,length).

Can assign Description

Attribute
$name
$desc
$ident
$objtype

YES
YES
NO
YES

$objsubtype

YES

name of the field or variable
description of the field or variable
unique numeric identifier of the field or variable within its group
field or variable type; this is a constant: kCharacter, kInteger, kNumber,
kDate, kBoolean, kSequence, kPicture, kList, kBinary, kItemref, or
kFieldname
field or variable subtype; this is a constant and depends on $objtype
For character fields: kSimplechar, or kNatchar
For integer fields: kLongint, or kShortint

For number fields: kFloatdp, k0dp,k1dp, k2dp, k3dp, k4dp, k5dp, k6dp,
k8dp, k10dp, k12dp, or k14dp
For date fields: kDate1900, kDate1980, kDate2000, kTime, or kDatetime
For other types: 0 (kFalse) is returned
length of a field or variable of type character
initial value for the local, format, or library variable: for example,
$clib.$libvardefs.LIB1.$objinitval returns the initial value for the library
variable LIB1
true if the field is initially null
true if nulls are not allowed for the field
parameter number for local variables which are parameters (local variables
only)
true if at least one index exists for the field
true for binary fields if data is truncated
$readbinary(offset,length) reads part of a field's binary data from disk into
the field
$writebinary(offset,islast) writes a field's binary data to disk only replacing
the specified part of that field's data on disk
returns the size of the data stored on disk
returns the size of the data stored in a field in memory, for example, a Short
number (0..255) field type returns 1 as its length

YES
YES

YES
YES
NO

YES
NO
NO

NO

NO
NO

$objsublen
$objinitval

$initnull
$nonull
$parmno

$isindexed
$truncated
$readbinary

$writebinary

$datadisklen
$datafieldlen

