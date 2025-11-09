# Send Finder event

Sends Finder events to the standard Macintosh Finder, allowing Omnis libraries to manipulate files and control system functions on the local Mac.

**Platform:** macOS

**Parameters:**
- Finder event message (see event types below)
- Parameters list (optional, varies by event)

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Send Finder event {event-message [(parameter1[,parameter2]...)]}
```

## Description

This command sends one of the Finder events to the standard Macintosh Finder. With the exception of the `Open Files` and `Print Files` messages, events in this group can only be sent to the local Finder.

The Finder event suite allows your Omnis libraries to manipulate files on your hard disk. If the events are accepted, the flag is set to true.

### Available Finder Events

- **Show About**
- **Get File Info**
- **Duplicate Files**
- **Make Alias For Files**
- **Open Files**
- **Print Files**
- **Reveal Files**
- **Share Files**
- **Empty Trash**
- **Restart Macintosh**
- **Show Clipboard**
- **Shutdown Macintosh**
- **Sleep Macintosh**

### File Manipulation Events

The following events act directly on the local Finder in a way that will be familiar to Mac users, since they can be found on the Finder's pull-down menus:

- `Get File Info`
- `Make Alias For Files`
- `Reveal Files`
- `Share Files`
- `Duplicate Files`

If run without parameters, these events bring up a standard dialog window, allowing one or more files or folders to be selected for action. Pathname parameters can also be entered from the keyboard using Apple syntax; see the appropriate Apple reference manuals.

### System Control Events

The following messages are self-explanatory and take no parameters:

- `Empty Trash` â€” Permanently removes deleted files
- `Show About` â€” Shows the 'About' information for the computer
- `Restart Macintosh`
- `Show Clipboard`
- `Shutdown Macintosh`
- `Sleep Macintosh` â€” For use with portable and PowerBook Macs

### Remote Operations

The `Open Files` and `Print Files` events can be used to launch and print files on remote Macintosh computers.

## Examples

```omnis
Send Finder event {Get File Info ('Macintosh HD:Desktop folder:Microsoft Word')}
```

```omnis
Send Finder event {Empty Trash}
```

```omnis
Send Finder event {Show About}
```

```omnis
Send Finder event {Restart Macintosh}
```

```omnis
Send Finder event {Show Clipboard}
```

```omnis
Send Finder event {Shutdown Macintosh}
```

```omnis
Send Finder event {Sleep Macintosh}
```

```omnis
Send Finder event {Open Files('YourMac:Mac HD:Apps:AnApp:Doc2')}
```

```omnis
Send Finder event {Print Files('MacNum:Mac HD:Apps:AnApp:MyDoc')}
```

```omnis
Send Finder event {Open Files ('Macintosh HD:AppleDoc')}
```

The last example is the same as double-clicking on the AppleDoc icon.