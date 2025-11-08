List Column
Notation

[$root.$hashvars.]#L1.$cols.COLUMNNAME.Attribute

Attribute

a list column attribute, a column within #L1 for example

A list column is a field or variable defined as part of the list. To add a new column to a list, use
[notation.]LISTNAME.$cols.$add('FieldName').

Can assign Description

Attribute
$fieldname
$coltype

YES
NO

field or variable name of the list column
returns the column field or variable type as a constant: kCharacter, kInteger,
kNumber, kDate, kBoolean, kSequence, kPicture, kList, kBinary, kItemref,
or kFieldname
returns the column field or variable subtype as a constant depending on
$coltype
For character fields: kSimplechar, or kNatchar
For integer fields: kLongint, or kShortint
For number fields: kFloatdp, k0dp,k1dp, k2dp, k3dp, k4dp, k5dp, k6dp,
k8dp, k10dp, k12dp, or k14dp
For date fields: kDate1900, kDate1980, kDate2000, kTime, or kDatetime
For other types: 0 (kFalse) is returned
field length of a list column of type character

$colsubtype

NO

$colsublen

NO

