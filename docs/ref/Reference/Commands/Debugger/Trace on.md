# Trace on

Enables trace mode to send all subsequent commands to the trace log and display the current command in the procedure editor.

**Platform:** All

**Parameters:**
- `Clear trace log` (optional) - Deletes all existing entries before new lines are added to the log

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Trace on [(Clear trace log)]
```

This command allows you to turn on trace mode at a point in a procedure where you suspect there may be a problem or some code which is difficult to follow. In trace mode, the topmost procedure design window which has debug menus visible (if such a window is open) is continually changed to show the command being executed.

When in trace mode, a trace log is maintained. This contains the format name, procedure number, and command text for all procedures which are executed in trace mode or single-stepped. Error messages, breakpoints, and other debug events which occur in trace mode are also entered in the trace log.

The `Clear trace log` option deletes all existing entries before new lines are added to the log.

## Trace Log Window

The debugger Options menu contains an "Open trace log" item which opens the trace log window or brings it to the top. This window allows the trace log to be viewed, cleared, or printed, and the maximum number of lines in the trace log can be altered.

Double-clicking on a line in the trace log causes a procedure design window to be opened or brought to the top with the appropriate command displayed. If Shift is pressed when double-clicking, a new procedure design window is opened in preference to changing the identity of the format displayed in the existing procedure design window.

If the double-clicked line in the log is a field value line, the value window for that field is opened.

**Note:** The trace log is not adjusted when procedures are modified. This means that trace log lines may point to the wrong command or no command if the format containing that procedure has been modified.

If the Design menu is unavailable (in runtimes, for example), the command does nothing.

## Examples

```omnis
Trace on
; This bit of code is bad
Trace off
; This bit works
```

**See also:** `Trace off`