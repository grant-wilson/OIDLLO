Library

Notation

[$root.]LIBRARYNAME.Attribute

Attribute

a library attribute

A library file stores all the formats, variables and preferences associated with a library. In particular, a
library file contains the groups $files, $windows, $reports, $menus, $searches that contain all the formats
for the library. To add a new library use $libs.$add(pathname,kTrue,libraryname): this will overwrite a
library if it already exists. A library has all the standard attributes together with the following:

Attribute
$name
$shared
$locked
$extension
$pathname
$disksize
$freesize
$userlevel
$controlproc
$ignoreExternal
$libvars
$libvardefs
$files

Can assign Description

YES
YES
YES
NO
NO
YES
NO
NO
YES
YES
NO
NO
NO

name of the library
true if the library file is open in shared mode
true if the library is locked (not reversible)
true if the library is an extension library
path name to the library file on disk
total disk size of the library file (in bytes)
estimated free bytes within the library file
current user level of the library
control procedure associated with the library
ignore external mode for the library
group of library variables
group of library variable definitions
group of file formats in the library

$windows
$reports
$menus
$searches
$formats
$prefs

NO
NO
NO
NO
NO
NO

group of window formats in the library
group of report formats in the library
group of menu formats in the library
group of search formats in the library
group of all formats in the library
the library preference objects

