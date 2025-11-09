# Close client import file

This command closes the current client import file. After finishing with the current import file, be sure to close it using this command. If the file is already closed, nothing will happen. If it is open, Omnis will ensure that all current data is flushed to the file and the file is closed. The import file must be closed before you import the data into an Omnis data file.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Close client import file
```

## Example

```omnis
; Get file from VAX
Set client import file name {xprImportFile}
Open client import file
Perform SQL {select * from customers}
Retrieve rows to file
Close client import file
If flag true
    OK message {Comms with Vax successful}
Else
    OK message {Comms with Vax unsuccessful}
    Quit procedure
End If
; Next, you import the fields from the file
; using a While loop with an Import field from
; file command. Not a good way of downloading,
; but the file could be imported by another
; program, such as a spreadsheet.
```