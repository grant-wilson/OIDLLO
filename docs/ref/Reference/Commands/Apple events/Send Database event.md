# Send Database Event

Sends a Database event to the current event recipient, allowing Omnis to communicate with other applications that implement Database events. The flag is set if the event is accepted by the recipient.

**Platform:** macOS only

**Parameters:**
- Database event message (see Database events section below)
- Parameters list (varies by event)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Send Database event {event-message [(parameter1[,parameter2]...)]}
```

## Description

This command sends Database events to the current event recipient. These events allow Omnis to send and receive data from similar applications, including spreadsheets, that contain fields and row/column database structures (tables), provided they implement Database events. 

Database events use the standard terminology of "Table" where Omnis uses file formats. Omnis can be run as a networked data server for any other application on the network and in this configuration would be Client/Server.

The following abbreviations are used throughout this documentation:
- **CRB**: Current Record Buffer
- **RSN**: Record Sequence Number

## Database Events

### General Database Events

These general commands are used to interrogate or set values in a database.

| Apple Event Name | Omnis Database Command | Command Parameters | Action When Received by Omnis | Action When Sent by Omnis |
|-----------------|------------------------|-------------------|-------------------------------|---------------------------|
| Get Structure | `Get field type` | FieldName, ResultField | Returns field type of FieldName to client | Sets text in ResultField to be field type of FieldName |
| Does Object Exist | `Does field exist` | FieldName | Returns Boolean (0/1) if FieldName does not/does exist | Sets Omnis flag to true/false if FieldName does/does not exist at the server |
| Get Data | `Get field` | FieldName, ResultField | Returns value from CRB corresponding to FieldName | Gets data from FieldName and returns data into ResultField (CRB) |
| Set Data | `Set field` | Value, FieldName | Sets data in Omnis CRB field 'FieldName' to be Value | Sets the data of FieldName in the remote server to be Value |
| Get Data Size | `Get field size` | FieldName, ResultField | Returns data size in bytes for FieldName | Returns the data size of FieldName in bytes into ResultField |

### Record Events

These database events are used with complete Omnis records (records or rows in other applications). The `Send Database event {Define Returns}` command allows Omnis to define fields as the source and destination of `Next`, `Previous`, `Insert`, and `Update` operations.

| Apple Event Name | Omnis Database Command | Command Parameters | Action When Received by Omnis | Action When Sent by Omnis |
|-----------------|------------------------|-------------------|-------------------------------|---------------------------|
| Does Object Exist | (none) | N/A | Returns true/false if RSN | N/A |
| Get Data | `Next` and `Previous` | ... | Returns record with requested RSN (or nearest following/previous RSN) | Returns next/previous sequenced record into previously defined Omnis fields |
| Set Data | `Update` | ... | Sets requested RSN to data specified | Sets server record with Omnis defined fields |
| Delete Element | `Delete record` | ... | Deletes Omnis record with RSN specified by client | Delete record as defined by defined fields from server table |

### Table Events

A table is a collection of rows and columns in a database or spreadsheet. For Omnis, this equates to the combination of an Omnis file Format and corresponding data file, and takes the name of the file Format as a parameter. Omnis keeps a "table index" (record pointer) for the table that is currently being used for database events in order that record (row) operations can be performed.

The `Send Database event {Use table ('TABLENAME')}` command must be issued with a valid table name (file Format name for Omnis) that will be used for all subsequent record (row) operations. This command sends the `Does Object Exist` event before setting the current active table to ensure that there is such a valid table, and also resets the "table index" to point to the first record in that table. `Use Table` may also be used to reset the table index to the first record in a table.

| Apple Event Name | Omnis Database Command | Command Parameters | Action When Received by Omnis | Action When Sent by Omnis |
|-----------------|------------------------|-------------------|-------------------------------|---------------------------|
| Does Object Exist | `Does table exist` | TableName (File Format name when sent to Omnis) | Returns Boolean (1/0) if TableName does/does not exist | Sets Omnis flag to true/false if TableName does/does not exist at the server |
| New Element | `Insert` | ... | Inserts Omnis record with values specified by event issued by client | Adds record to server table with values defined by defined fields |

## Examples

### Data Entry Example

This set of procedures shows how data entry can be handled remotely. Several pushbuttons are put on the local window to mimic the standard Omnis buttons, with procedures behind them to handle data in the server library with file format `f2`.

Commands demonstrated:
- `Send Database event {Define Returns}`
- `Send Database event {Use table}`
- `Send Database event {Insert}`
- `Send Database event {Previous}`
- `Send Database event {Next}`
- `Send Database event {Update}`

```omnis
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
    ; resets format variable and fields at the end of event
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
```

The following procedures run behind pushbuttons:

**Example of 'Next' pushbutton:**

```omnis
If #CLICK
    Calculate #F as 1
    Send Database event {Next}
    Redraw windows
    If flag false
        OK message {No more records}
    End If
End If
```

**Example of 'Insert' pushbutton:**

```omnis
If #CLICK
    Calculate EDIT_TYPE as 1
    Clear range of fields #S1 to #S5
    Clear range of fields #1 to #60
    Redraw windows
    SNA set current field {#S1}
    Enter data
End If
```

### Changing a Field Value

This example procedure prompts for a recipient library and then changes the value of a field in the current record buffer.

Commands demonstrated:
- `Send Database event {Does field exist}`
- `Send Database event {Set Field}`

```omnis
If #CLICK
    Local variable TEMP (Character 10000000)
    Calculate TEMP as 'Not known'
    Prompt for event recipient {Betas}
    ; prompts for the library, and tags it
    Send Database event {Does field exist ('CONTACT')}
    ; just to confirm its name
    If flag true
        OK message {Contact name [CONTACT] found; OK to change to 'Not known'}
    Else
        OK message {Sorry, can't find CONTACT; quitting procedure}
        Quit procedure
    End If
    Send Database event {Set Field ('CONTACT', TEMP)}
    If flag true
        OK message {CONTACT now changed to[TEMP]}
    Else
        OK message {Failed to set remote field}
    End If
End If
```

### Additional Examples

**Checking if a table exists and getting field data:**

```omnis
Send Database event {Does table exist ('Beta sites')}
If flag false
    OK message {Sorry, 'Beta sites' not found}
Else
    Send Database event {Get field ('CO_NAME','%%S4')}
    ; Note use of quotes round local variable %%S4
    OK message {Returned value is [%%S4]}
End If
```

**Getting field size:**

```omnis
Local variable DATASIZE (Character 10000000)
Send Database event {Get field size ('CHARFIELD','DATASIZE')}
OK message {Field 'CHARFIELD' has room for [DATASIZE] characters}
```

**Getting field type:**

```omnis
Local variable DATATYPE (Character 10000000)
Send Database event {Get field type ('CHARFIELD','DATATYPE')}
OK message {Field CHARFIELD is of type [DATATYPE]}
```

**Example of 'Delete' pushbutton:**

```omnis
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
```