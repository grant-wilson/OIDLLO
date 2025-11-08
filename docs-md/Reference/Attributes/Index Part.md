Index Part

Notation

[$root.$libs.LIBRARYNAME.$files.]FILENAME.$head.$indexes.
INDEXNAME.$parts.PARTNUMBER.Attribute

Attribute

an index part attribute

Compound indexes have index parts in the $parts group for a particular index. You can add Index parts
with $add(field name, upper case, indexed length) and removed them with $remove(field number or index
part).

Attribute
$obj
$format
$index
$fieldname
$fieldlength
$uppercase

Can assign Description

NO
NO
NO
YES
YES
YES

object containing the object (may be empty)
format containing the object (may be empty)
index for the index part
field name of the object
length of field indexed for the index part
true for upper case only entry fields

Data File
Notation

[$root.$datas.]DATAFILE.Attribute

Attribute

an open data file attribute

An Omnis data file stores the data, indexes, and data dictionary for an Omnis library. The $datas group
contains all the currently open data files. The attributes $clib, $dlib, and $libs are duplicates here because a
data file name can be specified before any file format name or field name. To open a new data file, use the
notation $datas.$add(path,create,iname). This opens a data file at path with internal name iname. With
create as kTrue, you create the file if it does not exist. A data file has all the standard attributes in addition
to the ones below.

Attribute
$name
$clib
$dlib
$libs
$shared
$pathname
$disksize
$freesize
$extrasize
$slots
$segments

Can assign Description

YES
NO
NO
NO
YES
NO
NO
NO
NO
NO
NO

name of the data file
current library
design library
group of open library files
true if the file is open in shared mode
path name of the data file (first segment) on disk
total disk size of the file (in bytes)
estimated free bytes within the file
number of bytes of overhead in file for directory and similar structures
group of slots within the data file
group of segments for the data file

