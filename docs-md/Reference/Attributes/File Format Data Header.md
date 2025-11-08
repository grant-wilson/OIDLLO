File Format Data Header

Notation

[$root.$libs.LIBRARYNAME.$files.]
FILENAME.$datahead.Attribute

Attribute

a file format data header attribute

A file format data header stores information about the current file mode, data file, and CRB for the specified
file format.

Attribute
$filemode
$ddata
$slot

Can assign Description

YES
YES
NO

returns the current file mode: kReadwrite, kReadonly, kMemory, or kClosed
default data file for the file format
slot used by the file format

