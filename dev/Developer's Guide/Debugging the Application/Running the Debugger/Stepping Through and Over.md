## Debugging Commands

The command resets the go point and changes the button to **Go**. This lets you examine field values and then restart the procedure.

### Handling Runtime Errors

You can also start debugging unexpectedly when an error occurs in a running procedure. At any point while running an Omnis program, you can get a runtime error. Omnis displays the debugger with the go point at the line that encountered the error. It displays the error message in the status area of the debugger. You can then use the various inspection tools to figure out why the error occurred, fix it, and continue.

### Debug Menu Options

You can also use the **Debug >> From Line** hierarchical menu to run the procedure from the currently selected line rather than the go point. The submenu items include the ability to:

- Go
- Step
- Step Over
- Trace from the current line (see below) instead of from the go point

The **To Line** hierarchical menu lets you Go or Trace from the go point to the current line, which becomes a one-time breakpoint (see below).

## Stepping Through and Over

Most of the time in debugging you will want to step through your code rather than just running it. Stepping through the code lets you have much more control over when to start and stop procedures and lets you carefully examine fields, variables, and the procedure stack at specific points in the program. You use stepping in conjunction with breakpoints (see below) to completely control the debugging of your code.