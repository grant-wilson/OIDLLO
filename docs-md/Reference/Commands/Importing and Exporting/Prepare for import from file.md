Prepare for import from file

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

Data format
Prepare for import from file {data-format}
data-format is one of the following:
Dif
Sylk
dBase
Lotus
Delimited (commas)
Delimited (tabs)
One field per line
Omnis data transfer

This command prepares Omnis for a series of Import data commands. The import format for the data must
be specified as the parameter, otherwise an error will occur. The parameter can contain square bracket
notation but must evaluate to a valid import format name. The Set import file name command is used to
specify the name of the file to be read in.

If the data matches the specified import format, then the flag is set. However, if the data does not match the
import format, the flag is cleared.

When data is imported via a procedure rather than the Utilities menu, a window must be opened which
defines the fields in which the incoming data must be placed. The example below shows a typical import
data procedure.

A control procedure can be used in conjunction with the Import data command. See Set library control
procedure.
Open window W_import_window
; Set control procedure (optional)
Set import file name {data1.DBF}
Prepare for import from file {dBase}
While flag true

Prepare for insert
Import data
Update files if flag set

End While
Close import file

If there are too few fields on the window, imported fields will be lost. If there are too many, the extra fields
are cleared.

Speeding up import
The Do not flush command can be used to speed up the import when there is only one user logged into the
data file. See Do not flush command.

Translation
The names of the import data formats are translated in some foreign language versions of Omnis. We
recommend that you use the following technique to avoid language-dependent import formats:
Set current list %EXPLST
Build export format list (Clear list)
Prepare for import from file {%EXPLST(1,5)}
; Line 5 is Delimited (commas)
; always!

