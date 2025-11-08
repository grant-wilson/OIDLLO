Set default data file

Platform:
Parameters:
Syntax:

All

Reversible:

YES

Flag affected:

NO

File or list of files

Set default data file {file1[,file2]...}

This command sets the default data file to be the current data file. Normally, file formats are associated with
whatever the current data file is, at the time of execution. Set current data file is used to change the identity
of the current data file. As the current data file changes, the file formats are associated with the changed
current data file.

The Set default data file command sets the data file, for the specified file format or list of file formats, to be
fixed at whatever is the current data file at the time when the command executes. In other words, it creates
an association between a list of file formats and the particular data file that was current. For these file
formats, the data file becomes fixed (that is, the "default" data file) and does not change whenever the
current data file changes. The association can be broken with either a new Set default data file or a Floating
default data file command.

When the default data file for a file is closed, that file reverts to a floating state. This means that default
data file for that file reverts to the current data file and changes when the current data file changes.

The Set default data file command does not change the flag but is reversible, that is, when the command is
reversed, the previous default data files are restored. A runtime error occurs if there are no data files open
when the command is executed.

Open library {MYLIB}
Open data file {D1}
Open data file (Do not close other data) {D2}
Set default data file {FCLIENTS, FINVOICES}
Set current data file {D1}
Set main file {FCLIENTS}
; this refers to the D2 data file,
; not D1 (which is the current data file)
Open window WCLIENT

See Floating default data file, Set current data file.

