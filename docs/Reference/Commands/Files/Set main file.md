Set main file

Platform:
Parameters:
Syntax:

All

Reversible:

YES

Flag affected:

NO

File format name

Set main file {file-name}

This command selects the "main file" format. Set main file is an essential command which must be
executed before data can be manipulated. Data can be deleted and inserted only in the file designated as the
main file. The file designated must not be memory-only or closed.

The main file setting also determines which connected files are located when finding records with
Find/Next/Previous, and which connections are updated. As each main file record is read, the connected
records are automatically read in and made available for editing. When the main file is edited or inserted,
all connections to its parent files are updated, unless the parent file is closed.

If Omnis attempts to execute a command which requires a main file before the main file is set, then an error
occurs. If the data file is not opened when the main file is set, Omnis will try to open the default data file,
and, if this is unsuccessful, will display the Change data file dialog box so that the end-user can select or
create a data file.

Changing the main file after a Prepare for... command does not cancel Prepare for mode. When an update
is encountered, the main file set at the time of the last Prepare for is used. (See Prepare for edit, Prepare for
insert.)

If the command is used as part of a reversible command block, then the main file is reset to its previous
value when the procedure containing the reversible commands finishes.

Multiple open data files
If more than one data file is open, there is only one main file setting shared by all open data files. If you do
not qualify a file format name with a data file, the current data file is assumed unless you have created an
association between the file format and another data file using the Set default data file command.
12. Stock_control
-----------------
If COST>PRICE

Set main file {FSTOCK1}
;...carry out some commands

Else If COST<PRICE

Set main file {FSTOCK2}
;...carry out some commands

End If

Set main file {FMAIN}

This example uses a reversible block to return the main file to its former setting after the procedure
terminates
Begin reversible block

Set main file {FMINV}

End reversible block

Call procedure INVOICE/34 {Insert invoices}
;  Now quit procedure and put main file back

This changes main file after the Prepare for... command:
Set main file {FSTOCK1}
; FSTOCK1 is cleared
Prepare for insert
Set main file {FSTOCK2}
Enter data
Update files
; Record is inserted into FSTOCK1
; All read/write files in CRB are updated and
; parent connections to FSTOCK1 are updated.

