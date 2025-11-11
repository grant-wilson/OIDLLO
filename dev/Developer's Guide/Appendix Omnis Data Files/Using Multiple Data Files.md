# File Reorganization and Multiple Data Files

## Automatic File Reorganization

When you make a change to a file format and close the design window, Omnis automatically checks to see if reorganization is necessary. There is also an option in the Modify File format menu to initiate the check. 

Reorganization is not required if you:
- Change the length of a character or national field
- Change the number of decimal places in a number field
- Add a field

### Check Data File Option

The **Check Data File** option, available from the **Data File Tools** submenu in the **Utilities** menu, allows you to check all the file formats at once. Selecting this option opens the Check data file dialog.

You can turn off the **Prompt For Reorganize** option by using the **File >> Omnis Preferences >> Options** menu item.

## Using Multiple Data Files

It is possible to open more than one data file at the same time. A file format in a library can have more than one current record buffer (CRB) associated with it.

### Current Data File

At any instant, there is a current data file, and all operations that involve data use that data file. When another data file opens, that file becomes the current file. 

To deal with the situation where you have more than one CRB associated with a file format, the notation `DATAFILE.FILENAME` refers to fields in one or other of the CRBs. You can specify the internal name for a data file as you open it using the procedure command `Open data file`. The default is to remove the path and DOS extension from the physical file name. 

The command `Set current data file` specifies a particular data file as the current data file.

### Main File

The main file is the only file into which you can insert or delete records. You can have several open data files but they share one main file. The main file doesn't change when you change the current data file.

A `Set main file` command uses the current data file by default. This behavior is known as "Floating default data file" and means that any references to a file format or its fields use the current data file unless you specify otherwise. 

To reverse the `Set default data file` command, you run the command `Floating default data file`. See the Omnis Reference for details.