# Send command

Sends a command or series of commands as text to the current DDE channel.

**Platform:** Windows only

**Parameters:** Command text

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Send command {command-text}
```

## Description

DDE command, Omnis as client. This command sends a command or a series of commands as text to the current channel. These commands must conform to whatever syntax rules apply to the server program.

The command-text syntax must conform to whatever syntax rules apply to the server program.

The DDE syntax dictates that the commands be enclosed in square brackets, and Omnis attaches special meaning to them in strings. Therefore, it may be necessary to put the command text into one of the Omnis string variables. For example:

```omnis
Calculate #S1 as '[command-text]'
```

This puts the command text into `#S1`, and:

```omnis
Send command {[#S1]}
```

sends the command to the server. Alternatively, the command can be entered directly into the command parameter by doubling the first set of brackets, for example:

```omnis
Send command {[[releasecontrol]}
```

The flag is set if the server accepts the command(s).

## Syntax and Errors

When you send commands to Omnis, the syntax is defined by the text shown in the procedure editor. Scripts can be entered in Omnis, copied to the clipboard and then pasted into the client application. If the sent command returns an error to Omnis, the hash variables `#ERRCODE` and `#ERRTEXT` are used to store the error code and message.

## Example

```omnis
Set DDE channel number {2}
Open DDE channel {OMNIS7|COUNTRY}
If flag false
    OK message {Country library not running}
Else
    Calculate #S4 as 'OK message {Hi, this is DDE magic}'
    Send command {[#S4]}
    Send command {'Next'}
    Close DDE channel
    OK message {Update finished}
End If
```