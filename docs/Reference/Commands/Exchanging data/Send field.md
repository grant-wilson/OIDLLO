# Send field

Platform-specific DDE command for sending Omnis field values to a DDE server application.

**Platform:** Windows

**Parameters:**
- Field name
- Server data item name (optional)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Send field field-name [{server-data-item-name}]
```

## Description

DDE command, Omnis as client. This command sends the value of an Omnis field to the current DDE channel. An error occurs if the channel is not open. The command takes the Omnis field name and the server data item name as parameters. The data item name can contain square bracket notation. If the data item name is not specified, the Omnis field name is used.

The flag is set if the server program accepts the value.

## Examples

```omnis
Set DDE channel number {1}
Open DDE channel {OMNIS7|DDE2}
Calculate #S1 as '[TakeControl]'
Send command {[#S1]}
If flag false
    OK message {Error sending: [#S1]}
End If
Send field C_CLIENT {S_NAME}
Send field C_TOTAL {S_TOTALS}
```