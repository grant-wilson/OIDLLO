An exact match find on this index with a search string “HEXADECIMAL” finds any one of the three
records, depending on the order in the data file.

You can create compound indexes with a key value derived from more than one field in the same file
format.  You can type the names of the fields for the compound index in one of two ways:
•  Check the Indexed option for a field in the file format and then select the Index Options button
•  Select the New Index option in the Modify File format menu when the focus is in the list of indexes

You cannot use compound indexes with the standard Find button on a window because it allows you to
enter only the value of one field.  However, when you use the Find command in a procedure, and the
compound index is the only index for the indexed field in the Find, Omnis matches the values of the fields
in the compound index against the index key when it carries out an exact match find.

If the only index for a given field is the compound index, Omnis uses that index in all Find commands that
specify that indexed field.  If you specify two or more sort fields that happen to correspond to the fields used
in a compound index, Omnis uses the compound index to order the records.

Special Data File Attributes

There are several specific attributes you can choose in the attribute tool box for file formats that apply only
to Omnis data files:

q Insert as empty

automatically assign an initial empty value to the specified field whenever you insert a new record;
deselecting this option sets the initial value of the field to NULL.

q Set Connections

opens the Set connections window, where you can connect other file formats in the library to the
current file format; to connect a file, double-click on the file format name when the dialog opens; an
asterisk appears next to the file name; to deselect a file format, double-click again and the asterisk
disappears

q Estimate Disk Usage

opens a window in which Omnis calculates the amount of disk space required for a given number of
records based on the specifications of the current file format

(cid:73)(cid:32) If the file includes long character fields, pictures or other variable length fields, the

estimated disk space is much less accurate.

q New Index

places the cursor on the next line of the index list, ready for the entry of a new index name

q Check Data File

 checks the changes you make on an existing file format to see if the data stored in the data file for that
File needs reorganizing (see below)

q Set File Mode

the file mode of a file format determines how Omnis opens the file; the default setting for a new file is
Read/Write

(cid:73)(cid:32) You can use procedure commands to change the file mode of a file within a library.
There are four file modes:

q Read/Write

you can read and write to the file

q Read-only Files

you can read but not write to the file

You use this mode when you are only displaying or printing the data.  Omnis does not write the records in
read-only files to disk when it executes an Update files command, and any attempt to delete a record in a
read-only file causes an error.  In multi-user libraries, a read-only file is not re-read or locked when Omnis
executes a Prepare for update command.  It is good practice to make all files read only until they are
required for editing.  The procedure commands Set read-only files and Set read/write files change the file
mode.

q Memory-only files

builds file as one or more slots in the CRB; the main file may not be a memory-only file

q Closed Files

denies access to data held in a file to a particular level of user; all fields belonging to a closed file
appear empty when displayed on the screen

