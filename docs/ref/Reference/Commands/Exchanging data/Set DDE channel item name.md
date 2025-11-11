# Set DDE channel item name

Specifies the server data item name to which exported report data can be sent via DDE (Dynamic Data Exchange).

**Platform:** Windows

**Parameters:** 
- `server-data-item-name` - Name of the server data item to receive the exported data

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Set DDE channel item name {server-data-item-name}
```

This is a DDE command with Omnis acting as the client. When transmitting a Send to DDE channel report, Omnis takes the channel item name specified by this command and uses it as the server item name to which data will be sent.

The flag is cleared if the item name is too long, causing a memory allocation error.

Item names set by this command accumulate with each use until a `Clear DDE channel item names` command is issued.

## Example

Within a client library, a report format is created which sends the fields `ClF1`, `ClF2`...`ClF5` to the current channel. At the server end of the conversation, the fields are to be read into five fields `SVR1`, `SVR2`...`SVR5`. Before the report can be printed, the procedure must contain the following commands:

```omnis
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
```