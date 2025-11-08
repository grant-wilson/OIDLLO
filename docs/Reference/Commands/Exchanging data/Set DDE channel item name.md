Set DDE channel item name

Platform: Win only
Parameters:
Syntax:

Reversible:

NO

Server data item name

Flag affected:

YES

Set DDE channel item name {server-data-item-name}

DDE command, Omnis as client. This command specifies the server data item name to which the exported
report can be sent. When transmitting a Send to DDE channel report, Omnis takes the channel item name
and uses it as the server item name which is to be sent.

The flag is cleared if the item name is too long, thus causing a memory allocation error to take place.

The item names set in the command accumulate over each use of the command until a Clear DDE channel
item names is issued.

Within a client library, for example, a report format is created which sends the fields ClF1, ClF2...ClF5 to
the current channel. At the server end of the conversation, the fields are to be read into five fields SVR1,
SVR2...SVR5. Before the report can be printed, the procedure must contain the following commands:

See the following example.

Set report name Export_to_channel
Send to DDE channel
Set DDE channel number {1}
Open DDE channel {PROG|LIBRARY}
Send command {[[TakeControl]}
If flag true

Set DDE channel item name SVR1
Set DDE channel item name SVR2
Set DDE channel item name SVR3
Set DDE channel item name SVR4
Set DDE channel item name SVR5
Print report

End If

