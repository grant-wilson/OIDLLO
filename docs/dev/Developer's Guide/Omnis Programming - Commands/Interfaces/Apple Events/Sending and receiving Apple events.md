# Sending and Receiving Apple Events

This section discusses in general the way Omnis handles Apple events as both client and server. The technique of sending and receiving events using procedural text is given later in the Scripts section.

## Enabling Apple Event Reception

Except for the four 'required' events, Apple events will only be accepted by Omnis if the `Enable receiving of Apple events` command has been run in the library that is to receive them. When opened, an Omnis library has reception of Apple events disabled by default, and so `Enable receiving of Apple events` must be added to the library and run if all events are to be received. Once enabled in this way, `Disable receiving of Apple events` must be run within the library to return to the default. However, the four compulsory events are still accepted.

## Required Apple Events

Omnis must always respond to the four required Apple events, which may be created by another Omnis 7 library, or by another Macintosh application running under System 7. The actual way they are created will depend on the client application.

When received by Omnis, the compulsory events do the following:

- The 'Open application' event launches Omnis
- The 'Close application' event quits Omnis
- The 'Open documents' event prompts the user to load a library or Ad hoc report
- The 'Print documents' event prompts the user to open a library, and print a report or opens and prints the Ad hoc reports

## Supported Event Suites

With reception enabled, Omnis can respond to events in the following suites:

- Core events (usually sent from Finder to Omnis)
- Database events
- Error messages when receiving events

When an event is not accepted, then the Apple message `errAEEventNotHandled` is returned to the sender.

There is a default timeout period when an event sender is waiting for acknowledgment. This period is set by Apple and is not altered by Omnis; see Apple's System 7 Reference manual.

**Note:** Numeric values are accepted as character strings and data conversion to numbers will take place.

## Database Events and Tables

A table is simply described as a collection of rows and columns in a database or spreadsheet. For Omnis, this equates to the combination of an Omnis file format and corresponding data file, and takes the name of the file format as a parameter. Omnis keeps a table index (record pointer) for the table that is currently being used for database events in order that record (row) operations can be performed.

The `Send Database event {Use table ('TABLENAME')}` command must be issued with a valid table name (file format name for Omnis) that will be used for all subsequent record (row) operations. This Omnis command sends the `Does Object Exist` event before setting the current active table to ensure that there is such a valid table, and also resets the 'table index' to point to the first record in that table. `Use Table` may also be used to reset the table index to the first record in a table.

### Field Existence and Type

This example returns the type of the data in field `CHARFIELD` (Character, Boolean, etc.) and stores it in the Omnis field `DATATYPE`.

```omnis
Send DataBase event {Does field exist ('CHARFIELD')}

If flag true

OK message (Sound bell) {Yes, CHARFIELD exists.}

Else If flag false

OK message (Sound bell) {CHARFIELD not found.}

End If

Send DataBase event {Get field type ('CHARFIELD','DATATYPE')}
```

This example returns the size of the field `CHARFIELD` (character, Boolean, etc.) and stores it in the Omnis field `DATASIZE`.

```omnis
; mapping of Apple/Omnis data types?

Send DataBase event {Get field type ('#S5','DATATYPE')}

OK message {field [#S5] is of type: [DATATYPE].}

Send DataBase event {Get field size ('CHARFIELD','DATASIZE')}
```

Get size `CHARFIELD` returns the size of the field/container in Bytes, e.g.

```omnis
Local variable DATASIZE (Character)

Send DataBase event {Get field size ('CHARFIELD','DATASIZE')}

OK message {field 'CHARFIELD' has size of: [DATASIZE]}
```

### Setting and Getting Field Values

The next command:

```omnis
Send DataBase event {Set field ('#S1',#S5)}
```

Sets the value of the recipient field `#S1` to the value of the Omnis variable `#S5`:

```omnis
; This example sets #S1 from #S5

Send DataBase event {Set Field ('#S1',#S5)}

Redraw named fields #S1 to #S1
```

And to get the value, use:

```omnis
Send DataBase event {Get field ('#S1','CHAR_FIELD')}
```

Gets the value of the recipient field `#S1` and returns it to the Omnis variable `CHAR_FIELD`.

Similarly:

```omnis
Local variable Nets (Character)

Local variable Message_date (Short date 1980)

Set event recipient {('DocsCI:Q4O:V2:Contractors')}

Send DataBase event {Get field ('NETWORKS','Nets')}

Send DataBase event {Get field ('DATE','Message_date')}

OK message {Number of networks is [Nets] on [Message_date]}
```

**Note:** Differences in use of quote marks in the `Get field` and `Set field` commands. If quotes are used for the second parameter of the `Set` command, the actual string will be sent; i.e., the characters '#', 'S' and '5' in the example above.

## Finder Events

The `Send Finder` commands let you send many standard events to the Finder. However, only two of the events can also be sent and received over a network. Both are compulsory commands and can be received by libraries even when `Disable receiving of Apple events` has been run. These two commands are:

- `Send Finder event {Open Files}`
- `Send Finder event {Print Files}`

Sent without parameters, these commands prompt the user for filenames with a file open dialog.

⚠️ **Warning:** The command `Send Finder event {Empty Trash}` permanently removes deleted files. The "Are you sure?" warning is not given.