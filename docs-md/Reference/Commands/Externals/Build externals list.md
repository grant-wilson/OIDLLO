Build externals list

All

Platform:
Parameters:
Syntax:

Reversible:
¤ Clear list

YES

Flag affected:

YES

Build externals list [(Clear list)]

In Windows, this command builds a list of externals found in the EXTERNAL directory. On the Macintosh,
it builds a list of extensions found in the Omnis Extensions folder. The list created by this command has the
following columns and field types:

Windows

Macintosh

Column 1
FileName
(Char)
FileName
(Char)

Column 2
RoutineName
(Char)
RoutineName
(Char)

Column 3
RoutineIndex
(Number)
RoutineID
(Number)

Column 4
FileExtension
(Char)
RoutineType
(Char)

The following example shows how you can build a list of externals.
Format variable FLIST1 (List)
Set current list FLIST1
Define list (NAME,ROUTINE,IND,TYPE)
Build externals list

When an external routine is called, the internal list of routines is always searched before the current
resource path. If a full pathname for a file and a routine name is specified, only that path is searched. The
Clear list option clears the current list. The command becomes reversible with this option.

