# Breakpoint Menu

The rest of the Breakpoint menu is a list of all the current breakpoints. Choosing a breakpoint from this menu displays the line in the debugger. If you choose a breakpoint from the menu while holding down the Shift key, and if the breakpoint is not in the current format, Omnis displays the breakpoint in a separate debugger window.

## Breaking on Field Change

In the second section of the Field popup menu, there is a group of breakpoint options that let you set breakpoints based on field values.

### Break on Field Change

The **Break on Field Change** menu item tells the debugger to stop the procedure when the field value changes. The debugger puts a check mark against the line. Reselecting the same line toggles the break off. The status line displays the text "Break on field change (field)" when the break occurs.

Breaks on field change are marked with a "B" in values lists.

The debugger only tests for field breakpoints when procedures are running, so a field change during an Enter data suspension of a procedure will be immediately reported if there is a control procedure and delayed otherwise. If there are several field breaks at the same command, the debugger only displays one.

### One-time Breakpoint

The **One-time breakpoint** menu item puts a single-stop breakpoint on the line and marks the field with a "b" in values lists.

> **Note:** Setting a field value breakpoint slows down procedure execution considerably.