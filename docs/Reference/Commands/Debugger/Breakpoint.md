# Breakpoint

Places a breakpoint at a command line to pause procedure execution for debugging purposes.

**Platform:** All

**Parameters:** 
- `message` (optional) - Text message to display in the debug window when the breakpoint is triggered

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Breakpoint [{message}]
```

This command places a breakpoint at a command line in a procedure where you want to stop execution to check your coding. It does nothing if the Design menu is not available (that is, in runtime Omnis). A message can be included with the command which is displayed in the debug window when the break occurs.

At breakpoints, a procedure design window is opened with the current procedure loaded and the `Breakpoint` command line highlighted. In the procedure editor (including the debugger), you can examine the value of fields and variables using the Field popup menu. In Windows, the Field menu is viewed by right button-clicking on the field name. On the Macintosh, you must Option-click on the field name.

Following a breakpoint you can continue procedure execution by clicking the Go button or by using Step or Trace mode.

## Examples

```omnis
Open window WCONTROL
Calculate #1 as sqr(MASS/2)
Breakpoint {Check MASS and LIMIT}
If #1 >> LIMIT
   Call procedure 50
End If
```