# Set DDE channel number

Sets the DDE channel number to be used in subsequent DDE commands when Omnis acts as a client.

**Platform:** Windows

**Parameters:** Channel number (can be a calculation)

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Set DDE channel number {number}
```

This DDE command is used when Omnis acts as a client. It sets the channel number to be used in subsequent DDE commands. Each channel number identifies a particular conversation.

The channels are numbered from 1 to 8, and the flag is cleared if an invalid channel number is used. The channel number in a newly selected library defaults to 1. The channel number selected can be the result of a calculation. All subsequent channel commands function on the current channel number. To select another channel, a new `Set DDE channel number` command must be used.

## Examples

```omnis
Set DDE channel number {2}
Open DDE channel {OMNIS7|COUNTRY}
If flag false
    OK message {Country library not running}
Else
    Send command {Call procedure MINV/22}
    Call procedure DDE/10 {transfer data}
End If
```