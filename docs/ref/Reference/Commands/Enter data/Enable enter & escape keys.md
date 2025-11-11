# Enable enter & escape keys

This command enables the Enter and Escape keys, reversing the action of the `Disable enter & escape keys` command. On macOS, this includes the Cmd-period key combination.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Enable enter & escape keys
```

## Description

This command re-enables the Enter and Escape keys after they have been disabled. The Escape key refers to the Esc key on Windows and Linux, or Cmd-period on macOS.

In some libraries where users may accidentally press Enter and terminate enter data mode, it is useful to disable the Enter key. The Enter key can then be selectively re-enabled at appropriate points in the workflow.

## Examples

In the following example, a procedure behind the last entry field on a window is used to enable the Enter key:

```omnis
; last field on the window
If #BEFORE
    Enable enter & escape keys
End If
```

## See also

- `Disable enter & escape keys`