(cid:112)(cid:32) If you want to see the debug menus every time you open the procedure editor, use the
toggling menu item Design>>Debugger Options>>Default To Show Debug Menus.
Also, you can choose the Debug>>Read-only mode menu item to turn off the command
editor.  This lets you debug more quickly by eliminating the redrawing of the procedure
editor and constant list searching.  It also prevents accidental typing when you are
browsing your procedures.

The Go Point

The Go button is the button on the upper right side of the screen labeled “Go”.  As you will see, you can
toggle this button to various sorts of stepping.

If you are in the procedure editor, you can double-click on a line and click on the Go button.  This runs the
procedure from the selected line.  You can also run a procedure using the Modify>>Execute Procedure
menu item, which runs the procedure from line 1.

Once you are stopped in a procedure in the debugger, the next line the debugger will execute is the go point.
The debugger highlights this line and puts a “G” to the left of it in the margin.  You can also set the go
point with the Debug>>Set Go Point menu item, which sets the line you’ve selected in the procedure editor
to be the go point.  You can move around your program, changing the code that the debugger shows,
without changing the go point.  You can redisplay that line by choosing the menu item in the Debug menu
below the Set Go Point item.  This item gets set to the go point whenever you set it.

When you are running the procedure, the Go button becomes the Stop button that lets you stop execution.
When you click on this button, the debugger completes the current command.  It then makes the next

