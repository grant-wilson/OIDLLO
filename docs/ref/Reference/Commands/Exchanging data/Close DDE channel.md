# Close DDE channel

Closes a Dynamic Data Exchange (DDE) channel between Omnis Studio and another application.

**Platform:** Windows

**Parameters:**
- `All channels` (optional) - Closes all open DDE channels instead of just the current channel

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Close DDE channel [(All channels)]
```

## Description

This is a DDE command used when Omnis acts as a client. The command closes the current DDE channel. If the `All channels` option is specified, all open DDE channels are closed. 

No error occurs if the current channel is not already open.

## Examples

```omnis
Set DDE channel number {2}
Open DDE channel {OMNIS7|COUNTRY}
If flag false
    OK message {Country library not running}
Else
    Call procedure DDE/10 {Transfer data}
    Close DDE channel
    OK message {Update finished}
End If
```