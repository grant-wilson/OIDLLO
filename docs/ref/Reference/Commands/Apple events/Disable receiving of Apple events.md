# Disable receiving of Apple events

This command prevents Omnis libraries from being sent Apple events. When an Omnis library is launched, receiving of Apple events is disabled by default: this command is used to reverse the `Enable receiving of Apple events` command.

**Platform:** macOS

**Parameters:** 
- `Disable compulsory events` (optional) - When specified, disables all Apple events including the four compulsory events

**Reversible:** YES

**Flag affected:** YES

**Syntax:**
```omnis
Disable receiving of Apple events [(Disable compulsory events)]
```

## Description

All Apple events are disabled except the four compulsory events (Open application, Quit application, Open documents and Print documents), unless the `Disable compulsory events` option is specified.

When received by Omnis, the compulsory events do the following:

- **Open application** launches Omnis
- **Quit application** quits Omnis
- **Open document** loads a library or report
- **Print document** opens a library and prompts the user for a report to print

## Example

```omnis
Disable receiving of Apple events
Prepare for edit
Enter data
Update files if flag set
```