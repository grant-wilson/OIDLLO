Prepare for import from client

Platform: Win only
Parameters:
Syntax:

Reversible:

NO

Flag affected:

YES

Data format

Prepare for import from client {data-format}
data-format is one of the following:
Dif
Sylk
dBase
Lotus
Delimited (commas)
Delimited (tabs)
One field per line
Omnis data transfer

This command prepares to import records from the DDE client in the specified data format; it is a DDE
command, Omnis as server. The data referred to in the subsequent Import data commands are imported
from the DDE client. A single DDE Poke message received from the client contains a complete record. As
each field is received, it is read into the fields in the top window in field order.

If the imported record contains more fields than there are in the window, the extra ones are ignored.
Conversely, if there are too few, the extra fields in the window are left blank.

Open window W_import_data
Prepare for import from client {Delimited (tabs)}
While flag true

Prepare for insert
Import data
Update files if flag set

End While
End import

See also Prepare for import from file.

