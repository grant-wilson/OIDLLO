Programming with Data Files
This section tells you how to use Omnis data files.

The Current and Main Data Files

There is always a current data file just as there is always a design library or current session.  Most of the
maintenance commands work on the current data file by default, and you can refer to fields in the current
data file without a data file prefix.  As well, there is a main data file, which is the only file into which you
can insert records or from which you can delete records and that has special behavior for connected file
records.

See the commands Set current data file, Set default data file, and Set main data file in the Omnis Reference
for more information.

You can set the current data file through the File>>Change Data File menu item.  Changing or opening a
data file from the File menu always closes any other open data files.

When you choose this menu item, Omnis displays a file selection dialog that lets you choose the data file to
open.

When the option is selected, a dialog box opens that displays the data files in the current directory.  You can
also click on the New data file pushbutton to create a new data file.

