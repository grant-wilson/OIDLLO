Variable and Field Definition

Variable

Field

List

$objinitval
$objsubtype

$objsublen
$objtype

$initnull
$nonull
$truncated

$isindexed
$datadisklen
$datafieldlen

$readbinary $writebinary

$colcount
$cols
$isfixed

$line
$linecount
$linemax

Parameter

$parmno

All variables and file format fields are objects that you can use in the dot notation expressions.  All fields
are variables, but fields have some additional attributes related to data file storage.

The variable attributes give the  type, subtype, and character length of the data ($objtype, $objsubtype, and
$objsublen)  Character length applies only to character data.  In addition, variables have initial values (see
the discussion of variables in the section on Variables above) in $objinitval.
(cid:73)(cid:32) objinitval applies only to library, format, and local variables, not to file format fields.
Fields have some additional attributes:
q Whether to initialize the data as NULL ($initnull)
q Whether to allow NULL values at all ($nonull)
q Whether Omnis truncated binary data in a binary field ($truncated)
q Whether the field has an index ($isindexed)

q The size of the data on disk ($datadisklen)
q The size of the data in memory ($datafieldlen)

There are two methods, $readbinary and $writebinary, that read and write binary data to and from disk,
respectively.
(cid:73)(cid:32) These attributes relate to Omnis data files only, not to SQL tables.  See the appendix on

Omnis Data Files for information about these attributes.

A list is a variable that contains a variable number of lines, each of which consists of several columns of
data.  One line in the list is the current line; this lets you move through the list, keeping track of where you
are.
q The number of columns ($colcount)
q A group of the column names ($cols)
q a flag for lists without store long data set ($isfixed)
q The current line of the list ($line)
q The current number of lines in the list ($linecount)
q The maximum number of lines the list can have ($linemax)

A parameter is a kind of variable with a number ($parmno) indicating the parameter number in the
procedure parameter list.  All the attributes of variables, fields, and lists are available for a parameter; their
effect depends on the value passed at runtime.

