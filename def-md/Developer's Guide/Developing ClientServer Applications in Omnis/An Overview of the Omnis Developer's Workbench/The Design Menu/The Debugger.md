The Debugger

When you run a procedure, you automatically have access to the Omnis debugger.  This section describes
the several features of the debugger, including stepping, read-only debugging, tracing, breakpoints, variable
inspection, and options.  The Omnis debugger lets you see every line of Omnis code as it executes.

The debugger is an enhanced form of the procedure editor.  You can extend the procedure editor into the
debugger either through the Show Debug Menus menu item in the Modify menu for procedures or by
pressing Ctrl/Cmnd-Y.  This displays the debugging menu items in the procedure design screen along with
the Go/Stop button.

You can set the go point by double-clicking on a line; a “G” appears next to the line.

The Go button lets you run the procedure from the line you select; it changes to Stop, which lets you stop
the procedure on the current command.  When you press Stop, the debugger stops after the current
command and selects the next command in the debugger.

You also enter the debugger when Omnis encounters an error in a procedure.  When the error occurs, the
procedure design window appears with all the debugging features turned on and the offending procedure
line selected.  The error message appears in the status line.

Once you are on a line of code, you can step through the code a line at a time with the Debug>>Step menu
item, which changes the Go button to Step.  You can also step over procedure calls with Debug>>Step
Over and the Step Over button.

You can run a procedure, highlighting the lines as they execute, through the Debug>>Trace menu item.
You can also save a list of executed command in a trace log for later examination.

You can see the procedure stack through the Stack menu, which lists the procedures currently executing in
their nesting order.  You can use this menu to move to any of those procedures to examine values, or you
can return to that procedure using the Debug>>To Return menu item.

A breakpoint is a marker placed at a command that tells the debugger to stop executing with the command
displayed but not yet executed.  You can set a breakpoint that will stop execution once, then disappear; or a
permanent one that stops execution every time the procedure reaches the breakpoint.  You can also break on
a change in a field value or on a calculation involving a field becoming true.

The Field Popup menu, available by right-clicking or Option-clicking,
displays the field value and type, as discussed above.  It also displays the
various breakpoint options and lets you monitor the minimum and
maximum field values through the Field Popup menu as well, by
adding these values onto the end of the menu.

Right button/Option-clicking on the name of a format opens a Format
popup menu with options for Opening, Modifying, Renaming,
Duplicating, Deleting and Creating that type of format.  The options in
the menu depend on the type of format name clicked on.  For all but file
formats, the options are the same as the pushbuttons on the Format
Browser.  For the file format, you see these menu items:

q Open values list

This option opens a window with a list of all the fields with their values in that file.

