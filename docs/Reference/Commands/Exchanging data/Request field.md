# Request field

A DDE command that requests a data item from the DDE server when Omnis acts as a client.

**Platform:** Windows

**Parameters:**
- `field-name` - The name of the Omnis field to receive the data
- `server-data-item-name` - (Optional) The name of the data item on the DDE server. If not specified, the Omnis field name is used. Can contain square bracket notation.

**Reversible:** NO

**Flag affected:** YES (set if the command is successful)

**Syntax:**

```omnis
Request field field-name [{server-data-item-name}]
```

This command requests a data item from the DDE channel. An error occurs if the channel is not open. The command takes the Omnis field name and the server data item name as parameters. The data item name can contain square bracket notation. If the data item name is not specified, the Omnis field name is used. The flag is set if the command is successful.

## Examples

```omnis
Set DDE channel number {1}
Calculate #11 as 1
; Keeps trying until conversation opened or
; number of tries greater than 10
Repeat
   Open DDE channel {OMNIS7|DDE2}
   Calculate #11 as #11+1
Until #F|#11>10
Calculate #S1 as '[TakeControl]'
Send command {[#S1]}
If flag false
   OK message {Error: [#S1], Open tries = [#11]}
End If
Request field C_COMPANY {C_COMPANY}
Request field C_ADDRESS {C_ADDRESS}
Prepare for insert with current values
Enter data
Update files if flag set
```