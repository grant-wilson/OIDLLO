Trace on

Platform:
Parameters:
Syntax:

All

Reversible:
¤ Clear trace log

NO

Trace on [(Clear trace log)]

Flag affected:

NO

This command sends all subsequent commands to the trace log and displays the current command in the
procedure editor. It allows you to turn on trace mode at a point in a procedure where you suspect that there
may be a problem, or some code which is difficult to follow. In trace mode, the topmost procedure design
window which has debug menus visible (if such a window is open) is continually changed to show the
command being executed. Also when in trace mode, a trace log is maintained; this contains the format
name, procedure number and command text for all procedures which are executed in trace mode or single-
stepped. Error messages, breakpoints, and so on, which occur in trace mode are also entered in the trace log.
The Clear trace log option deletes all existing entries before new lines are added to the log.

There is an Open trace log item on the debugger Options menu which opens the trace log window or
brings it to the top. This window allows the trace log to be viewed, cleared or printed, and the maximum
number of lines in the trace log can be altered. Double-clicking on a line in the trace log causes a procedure
design window to be opened or brought to the top with the appropriate command displayed. If Shift is
pressed when double-clicking, then a new procedure design window is opened in preference to changing the
identity of the format displayed in the existing procedure design window.

If the double-clicked line in the log is a field value line, the value window for that field is opened. The trace
log is not adjusted when procedures are modified. This means that trace log lines may point to the wrong
command or no command if the format containing that procedure has been modified.

If the Design menu is unavailable (in runtimes, for example), the command does nothing .
Trace on
; This bit of code is bad
Trace off
; This bit works

See also Trace off.

