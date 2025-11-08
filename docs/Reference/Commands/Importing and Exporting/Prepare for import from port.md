Prepare for import from port

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

Data format

Prepare for import from port {data-format}
data-format is one of the following:
Dif
Sylk
dBase
Lotus
Delimited (commas)
Delimited (tabs)
One field per line
Omnis data transfer

This command prepares Omnis for importing data from a port. It is similar to the Prepare for import from
file command. The user can cancel the import of data while Prepare for import is waiting for data from the
port. If this happens, then Omnis clears the flag.

Set port name defines which port is used. On the Macintosh, the choice is 1 (Modem port) or 2 (Printer
port). In Windows 3.x, the choices are Com1:, Com2:, and so on.  See the following example.

Open window W_import_window
; Set control procedure (optional)
Set port name {1 (Modem port)}
Set port parameters {1200,n,7,2}
Prepare for import from port {Delimited (commas)}
While flag true

Prepare for insert
Import data
Update files if flag set

End While
Close port

