# Message timeout

Sets the time Omnis waits for DDE responses from other applications.

**Platform:** Windows

**Parameters:**
- `interval` - Time in seconds to wait for DDE responses

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Message timeout {interval}
```

This command specifies the time Omnis has to wait for DDE responses to messages sent to other applications. The command has a default value of 30 seconds when Omnis is started.

The following general purpose procedure sets up a DDE channel by increasing the message timeout by 5 seconds until successful. You pass three parameters to the procedure: the initial timeout, the channel number, and the program 'name|document'.

## Examples

```omnis
; 45. Open DDE
; Parameter LNUM (Short integer (0-255))
; Parameter LCHAN (Short integer (0-255))
; Parameter LPROGDOC (Character 10000000)

Set DDE channel number {LCHAN}
Repeat
    Message timeout {LNUM}
    Open DDE channel {LPROGDOC}
    If flag false
        Yes/No message {Give up 'Open DDE channel'?}
    End If
    Calculate LNUM as LNUM + 5
Until flag true
```