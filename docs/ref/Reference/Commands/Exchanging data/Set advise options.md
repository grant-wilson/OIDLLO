# Set advise options

Sets the events that trigger Omnis to send requested advise messages to a DDE client application.

**Platform:** Windows

**Parameters:**
- `Find/next/previous` - Sends advise values when Find/next/previous or Clear commands execute
- `OK` - Sends advise values when Enter Data or Prompted Find commands end with OK
- `Redraw` - Sends advise values when a Redraw command executes

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Set advise options [([Find/next/previous][,OK][,Redraw])]
```

## Description

This is a DDE command for when Omnis acts as a server. This command determines when Omnis is permitted to send requested advise messages to the client application. When the Accept advise requests option is active, Omnis will accept Advise requests from the client program. By default, the client program will only be advised of the requested values from Omnis when the `Send advises now` command is executed.

However, `Set advise options` specifies other events which will cause the values to be sent. There are three checkbox options available for this command:

- **Find/next/previous** - Sends the requested advise value whenever a Find/next/previous command or a Clear command is executed
- **OK** - Sends the requested advise value whenever an Enter Data command or Prompted Find command ends with an OK
- **Redraw** - Sends the requested advise value whenever a Redraw command is executed

Each of these options in `Set advise options` has its command equivalent within the Exchanging Data group, whose function is identical. These commands are listed as `Advise on Find/next/previous`, `Advise on OK`, and `Advise on redraw`.

## Examples

```omnis
Set server mode (Field requests,Advise requests)
Set advise options (Find/next/previous,OK)
OK message {Server mode for DDE enabled}
```

## See also

- `Send advises now`
- `Set server mode`
- `Advise on Find/next/previous`
- `Advise on OK`
- `Advise on redraw`