Clear DDE channel item names

Platform: Win only
Parameters:
Syntax:

Reversible:

YES

Flag affected:

NO

None
Clear DDE channel item names

DDE command, Omnis as client. This command clears all server data item names selected for use with a
print-to-channel report. It is used when exporting data via a DDE channel to another Windows application.
The channel item names become the item names into which the server places the fields printed in the
Omnis report.

Clear DDE channel item names clears all the item names set up with the Set DDE channel item name
command.

See the following example.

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

