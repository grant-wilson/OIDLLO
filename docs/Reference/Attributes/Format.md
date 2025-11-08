Format

Notation

[$root.$libs.LIBRARYNAME.]$formats.FORMATNAME.Attribute

Attribute

a format attribute

Format objects control the way Omnis stores, organizes, and presents your data. There are several kinds of
Omnis object: file, window, menu, report, or search. You can change these objects using notation; the
change takes place in memory, and you must use the Save format or Revert format commands to save the
format object to disk or revert to the last format object saved, respectively. You can use
$formats.$add(type,name) to add a format object to the library.

The $objs and $bobjs groups contain objects contained within the format object: for example, fields for
windows or search lines for searches. Use the notation
LIBRARYNAME.$formats.FORMATNAME.$objs.$makelist($ref.$name) to list the objects in a particular
format object.

A format object has the following attributes in addition to the attributes of a particular format type, a
window format for example. Not all these attributes apply to all kinds of format object.  See the breakdown
of object types in the attribute tree in the Omnis Developer’s Guide.

Attribute
$name
$desc
$canassign
$ident

Can assign Description

YES
YES
NO
NO

name of the format
description of the format
true if you can alter the object's value
unique numeric identifier of the format within its group

$formattype

$moddate
$createdate
$version
$disksize
$protected
$external
$fvars
$fvardefs
$datahead
$vals
$head
$objs
$bobjs
$procs
$formatdata
$toolgroup

NO

NO
NO
YES
NO
YES
YES
NO
NO
NO
NO
NO
NO
NO
NO
YES
NO

type of the format: kFile, kWindow, kReport, kSearch, kMenu, or kTable
(Omnis internal table such as color table)
last modification date for the format
creation date for the format
version information for the format
total disk size of the file (in bytes)
true if the format is protected (not reversible)
true if the format is external
group of format variables
group of format variable definitions
data header objects for a file format
group of field values for a file format
header objects for the format
group of objects for the format
group of background objects for a window format
group of procedures for the format
binary representation of the data for the format
a toolgroup object

