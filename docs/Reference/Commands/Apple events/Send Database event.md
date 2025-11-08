Send Database event

Platform: Mac only
Parameters:

Reversible:

NO

Flag affected:

YES

Database event message (see below)
Parameters list

Syntax:

Send Database event {event-message [(parameter1[,parameter2]...)]}

Send Database event {Does field exist ('fieldname')}
Send Database event {Get field type ('fieldname', 'datatype')}
Send Database event {Get field size ('fieldname', 'fieldsize')}
Send Database event {Set Field ('myfieldname', yourfield)}
Send Database event {Get field ('yourfield', 'myfield')}
Send Database event {Does table exist ('format')}
Send Database event {Use table ('thatformat')}
Send Database event {Define Returns ('source1'[,'source2']...)}
Send Database event {Next}
Send Database event {Previous}
Send Database event {Insert}
Send Database event {Delete}
Send Database event {Update}

This command sends one of the Database events to the current event recipient. The flag is set if the event is
accepted by the recipient.

These events allow Omnis to send and receive data from similar applications, including spreadsheets, that
contain fields and row/column database structures (tables; File Format names, for Omnis), provided they
implement the Database events. They use the standard terminology of "Table" where Omnis uses file
formats. Omnis can be run as a networked data server for any other application on the network and in this
configuration would be Client/server.

Database events
The following tables show the Omnis event messages used with the Send Database event command. The
name in the first column is the Apple term for the event. CRB is Current Record Buffer. RSN is Record
Sequence Number.

General Database events
The following table shows the Omnis event messages used with the Send Database event command, and the
parameters for each message. These general commands are used to interrogate or set values in a database.
The last two columns show the results when Omnis is the target and when it is the source of the events.

Apple Event
name

Get Structure

Omnis Database
command
message
Get field type

Command
parameters to send
event
FieldName,
ResultField

Does Object
Exist

Does field exist

FieldName

Get Data

Get field

FieldName,
ResultField

Set Data

Set field

Value, FieldName

Get Data Size

Get field size

FieldName,
ResultField

Action when event
received by Omnis

Action when event sent
by Omnis

Returns field type of
FieldName to client

Returns Boolean (0 /1)
if FieldName does not
/does exist

Returns value from
CRB corresponding to
FieldName

Sets data in Omnis
CRB field 'FieldName'
to be Value
Returns data size in
bytes for FieldName

Sets text in ResultField to
be field type of
FieldName
Sets Omnis flag to true /
false if FieldName does /
does not exist at the
server
Gets data from
FieldName  and return
data into ResultField
(CRB)
Sets the data of
FieldName in the remote
server to be Value
Returns the data size of
FieldName in bytes into
ResultField

Record events
The following database events are used with complete Omnis records (records or rows in other
applications). The Send Database event {Define Returns ('FIELD1','FIELD2','FIELD3' . . .)} allows Omnis
to define fields as the source and destination of "Next", "Previous", "Insert" and "Update".

Apple Event
name

Does Object
Exist
Get Data

Omnis Database
command
message
(none)

Database command
parameters to send
event
N/A

Next and Previous

...

Set Data

Update

Delete Element

Delete record

...

...

Action when event
received by Omnis

Action when event sent
by Omnis

Returns true/false if
RSN.
Returns record with
requested RSN (or
nearest
following/previous
RSN)
Sets requested RSN to
data specified.
Deletes Omnis record
with RSN specified by
client.

N/A

Returns next/ previous
sequenced record into
previously defined Omnis
fields

Sets server record with
Omnis defined fields
Delete record as defined
by defined fields from
server table.

Table events
A table is simply described as a collection of rows and columns in a database or spreadsheet. For Omnis,
this equates to the combination of an Omnis file Format and corresponding data file, and takes the name of
the file Format as a parameter. Omnis keeps a "table index" (record pointer) for the table that is currently
being used  for database events in order that record (row) operations can be performed.

The Send Database event{Use table ('TABLENAME') command must be issued with a valid table name (file
Format name for Omnis) that will be used for all subsequent record (row) operations. This Omnis command
sends the Does Object Exist event before setting the current active table to ensure that there is such a valid
table, and also resets the "table index" to point to the first record in that table. Use Table may also be used to
reset the table index to the first record in a table.

Apple Event
name

Does Object
Exist

Omnis Database
command
message
Does table exist

Database command
parameters to send
event
TableName. (File
Format name when
sent to Omnis)

New Element

Insert

...

Action when event
received by Omnis

Action when event sent
by Omnis

Returns Boolean (1/ 0)
if TableName
does/does not exist

Inserts Omnis record
with values specified by
event issued by client

Sets Omnis flag to true /
false if TableName does /
does not exist at the
server
Adds record to server
table with values defined
by defined fields

Data entry example
This set of procedures shows how data entry can be handled remotely. Several pushbuttons are put on the
local window, to mimic the standard Omnis buttons, with procedures behind them to handle data in the
server library with file format "f2".

The following commands are demonstrated:

Send Database event {Define Returns ('source1'[,'source2']...)}
Send Database event {Use table ('thatformat')}
Send Database event {Insert}
Send Database event {Previous}
Send Database event {Next}
Send Database event {Update}

Set window control procedure W_f2/239 {WConProc}
Set main file {f2}
Send Database event {Define Returns ('#S1','#1','#S2')}
; defines local fields for values from table f2
Send Database event {Use table ('f2')}
; the name of a File Format
Format variable EDIT_TYPE (SHORT INTEGER (0 TO 255))
; declares the variable for the control procs

239. WConProc
-------------
If #OK

; resets format variable and fields at

the end of event

If EDIT_TYPE=1

Send Database event {Insert}

Else If EDIT_TYPE=2

Send Database event {Update}

End If
Calculate EDIT_TYPE as 0

End If
If len(#S1)0

Enable fields 16 to 16
Enable fields 14 to 14

Else

Disable fields 16 to 16
Disable fields 14 to 14

End If
Redraw numbered fields 16 to 16
Redraw numbered fields 14 to 14

The following procedures run behind pushbuttons.
Example of 'Next' pushbutton
--------------------------------
If #CLICK

Calculate #F as 1
Send Database event {Next}
Redraw windows
If flag false

OK message {No more records}

End If

End If

Example of 'Insert' pushbutton
-----------------------------
If #CLICK

Calculate EDIT_TYPE as 1
Clear range of fields #S1 to #S5
Clear range of fields #1 to #60
Redraw windows
SNA set current field {#S1}
Enter data

End If

Changing a field value
The following example procedure prompts for a recipient library, and then changes the value of a field in
the current record buffer.

The following commands are demonstrated:

Send Database event {Does field exist ('fieldname')}
Send Database event {Set Field ('myfieldname', yourfield)}

If #CLICK

Local variable TEMP (Character)
Calculate TEMP as 'Not known'
Prompt for event recipient {Betas}
; prompts for the library, and tags it
Send Database event {Does field exist ('CONTACT')}
; just to confirm its name
If flag true

OK message {Contact name [CONTACT] found; OK

to change to 'Not known'}
Else

OK message {Sorry, can't find CONTACT; quitting

procedure}

Quit procedure

End If
Send Database event {Set Field ('CONTACT', TEMP)}
If flag true

OK message {CONTACT now changed to[TEMP]}

Else

OK message {Failed to set remote field}

End If

End If

The following additional commands are shown:

Send Database event {Does table exist ('format')}
Send Database event {Get field ('yourfield', 'myfield')}
Send Database event
{Does table exist ('Beta sites')}
If flag false

OK message {Sorry, 'Beta sites' not found}

Else

Send Database event {Get field ('CO_NAME','%%S4')}
; Note use of quotes round local variable %%S4
OK message {Returned value is [%%S4]}

End If

The following procedure fragments demonstrate two further commands:

Send Database event {Get field size ('fieldname', 'fieldsize')}
Send Database event {Get field type ('fieldname', 'datatype')}
Local variable DATASIZE (Character)
Send Database event
{Get field size ('CHARFIELD','DATASIZE')}
OK message {Field 'CHARFIELD' has room for [DATASIZE] characters}
Local variable DATATYPE (Character)
Send Database event
{Get field type ('CHARFIELD','DATATYPE')}
OK message {Field CHARFIELD is of type [DATATYPE]}

Finally, the current record buffer is deleted by:

Send Database event {Delete}
Example of 'Delete' pushbutton
------------------------------
If #CLICK

OK message {Are you sure you want to delete the current record?}
If flag true

Send Database event {Delete}
If flag true

OK message {Current record now deleted}

Else

Ok message {Delete event not accepted}

End if

End If

End If

