Data File Slot
Notation

[$root.$datas.]DATAFILE.$slots.SLOTNAME.Attribute

Attribute

a data file slot attribute

As Omnis writes data to disk, it creates a data file slot in the data file using the file format name. The name
of the data file slot must match the file format name.  If you rename one you must rename the other.  $slots
is the group containing the names of all the slots within a data file.

Attribute
$name
$issystem
$fieldcount
$recordcount
$avreclen
$maxreclen
$disksize
$uniquelocks
$datadict

Can assign Description

NO
NO
NO
NO
NO
NO
NO
YES
NO

name of the data file slot
true for a system slot
number of fields
number of records
average record length
maximum record length
total disk size of the file (in bytes)
true if the slot has unique locks
data dictionary in binary form

