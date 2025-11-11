# Close all windows

This command closes all open windows in all open libraries, and automatically cancels any working message.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Close all windows
```

## Description

The `Close all windows` command closes all open windows across all open libraries in the current Omnis session. When executed, it automatically cancels any working message that may be displayed.

## Examples

```omnis
Update files
Yes/No message {Have you deleted all for now?}
If flag true
    Close all windows
End If
```