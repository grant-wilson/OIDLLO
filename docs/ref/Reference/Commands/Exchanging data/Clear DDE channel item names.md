# Clear DDE channel item names

Clears all server data item names for a print-to-channel report when exporting data via DDE to another Windows application.

**Platform:** Windows

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Clear DDE channel item names
```

## Description

This is a DDE command where Omnis acts as a client. The command clears all server data item names that were previously selected for use with a print-to-channel report when exporting data via a DDE channel to another Windows application.

The channel item names become the item names into which the server places the fields printed in the Omnis report. `Clear DDE channel item names` clears all the item names that were set up with the `Set DDE channel item name` command.

## Examples

```omnis
Set DDE channel number {2}
Open DDE channel {EXCEL|SHEET1}
Send to DDE channel
Set report name RDDEXPORT
Clear DDE channel item names
Send command {[[TakeControl]}
; Double first [['s so Omnis accepts text
If flag true
    Set DDE channel item name {R1,C1}
    Set DDE channel item name {R2,C1}
    .
    .
    Set DDE channel item name {R50,C1}
    Print report
End If
```

## See also

- `Set DDE channel item name`