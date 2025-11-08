File Format Header

Notation

[$root.$libs.LIBRARYNAME.$files.]FILENAME.$head.Attribute

Attribute

a file format header attribute

A file format header stores information about the initial file mode, indexes, and connections for the file
format.

Can assign Description

Attribute
$filemode
$indexes
$conns
To add an Omnis connection, use $add(FILENAME).

YES
NO
NO

returns the initial file mode: kReadwrite, kReadonly, kMemory, or kClosed
group of open indexes
group of connected files

