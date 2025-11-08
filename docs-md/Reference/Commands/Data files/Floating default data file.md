Floating default data file

Platform:
Parameters:
Syntax:

All

Reversible:

YES

Flag affected:

NO

File or list of files

Floating default data file {file1[,file2]...}

This command sets the default data file as the current data file and changes whenever the current data file
changes. The Floating default data file command is used in libraries which open more than one data file at
once. The default behavior in Omnis is that, as each new data file is opened, it becomes the "current" data
file. The concept of a current data file is important when your commands refer to file formats without
specifying a data file. So, for example, the command
Set main file {FCUSTOMERS}

is ambiguous if more than one data file is open at the same time. To specify the data file to be used, you can
use Set default data file to associate a file format with the current data file. For example, to associate
FCUSTOMERS with DATA1.DF1, you can use:
Set current data file {DATA1}
Set default data file {FCUSTOMERS}

References to FCUSTOMERS are now equivalent to references to DATA1.FCUSTOMERS. The association
between FCUSTOMERS and DATA1 remains in effect even if the current data file is set to a different data
file. To return to the default state where the default data file "floats" to whatever the current data file is, you
can use:
Floating default data file {FCUSTOMERS}

The Floating default data file command sets the default data file, for the specified list of files, to be equal to
the current data file and allows it to change (float) whenever the current data file changes.

The command does not change the flag but is reversible, that is, the previous default data files are restored
when the procedure containing the command in a reversible block terminates.

See also Set default data file and Set current data file.

