# Enable receiving of Apple events

Enables the receiving of Apple events in Omnis.

**Platform:** macOS

**Parameters:** None

**Reversible:** YES

**Flag affected:** YES

**Syntax:**
```omnis
Enable receiving of Apple events
```

## Description

This command enables the receiving of Apple events. When an Omnis library is launched, receiving of Apple events is disabled by default, apart from the compulsory events. The compulsory events can be disabled using the `Disable receiving of Apple events` command with the Disable compulsory events option checked.

The Apple events Omnis receives may have been created by itself, another Omnis library, or by another System 7 application. A library in which `Enable receiving of Apple events` has been executed is able to receive the full range of Apple events implemented under Omnis 7.

When received by Omnis, the compulsory events do the following:

- **Open application** launches Omnis
- **Quit application** quits Omnis
- **Open document** loads a library or report
- **Print document** opens a library and prompts the user for a report to print

When enabled, Omnis accepts events from the Core event suite, the Database event suite, and the Finder event suite. The Core events received include Send data, Get data, and Do script (see the `Send core event` command). The Database events are described with the `Send database event` command. The Finder events are described with the `Send Finder event` command.

## Examples

Include the following line in your STARTUP menu if you want to enable Apple Events:

```omnis
Yes/no message {Do you want to accept Apple Events?}
If flag true
   Enable receiving of Apple events
End if
```

## See also

- `Disable receiving of Apple events`
- `Send core event`
- `Send database event`
- `Send Finder event`