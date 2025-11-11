Programming the Debugger in Procedures

You can control the debugger from your program by using the commands in the Debugger group.  These
commands effectively disappear when you remove the Design menu or set the Disable Debugger
Procedure Commands in the debugger Options menu.  See the Omnis Reference manual for a complete
description of the following commands.

The Breakpoint command breaks the program when Omnis executes it.  If you specify a message, it appears
on the status line when the break happens.

The Trace on command switches trace mode on, optionally clearing the trace log.

The Trace off command switches trace mode off.

The Send to trace log command adds a new line to the trace log containing the specified text.  The text can
contain square bracket notation.  You can then use the log as a notepad for your comments, field values, and
bookmarks in the code.  When the procedures are run,  double-clicking on trace log lines opens the design
windows at the appropriate points in the procedures.  See the Send value to trace log option to the Field
menu command below.

The Field menu command applies a field-menu command to a field list.  The field name list has the same
format as that for the Define list command, and can include file names and so on.  This command has
several options:
q Set break on field change

sets a field change breakpoint for each field in the list

q Clear break on field change

clears any field change breakpoints for each field in the list or all breakpoints if you don’t specify a
field list

q Set break on calculation

sets a calculated breakpoint for each field in the list; set the calculation for each field with the Set break
calculation command
q Clear break on calculation

clears any calculated breakpoints for each field in the list or all calculated breakpoints if you don’t
specify a list
q Store min and max

stores minimum and maximum values for each field in the list

q Do not store min and max

clears store min and max mode for each field on the list or all modes set if you don’t specify a list

q Add to active fields list

adds each specified field to the active fields list

q Remove from active fields list

removes each specified field from the active fields or all fields if you don’t specify a list

note: Fields with breakpoints or with store min and max mode set always appear on the active fields list.
q Send value to trace log

adds a line to the trace log for each field on the list; if you don’t specify a list, adds a line for all fields

q Send minimum to trace log

adds a line to the trace log with the minimum for each field on the list for which the debugger is storing
minimums; if you don’t specify a list, adds a line for all such fields

q Send maximum to trace log

adds a line to the trace log with the maximum for each field on the list for which the debugger is
storing maximums; if you don’t specify a list, adds a line for all such fields

q Send all to trace log

adds a value line to the trace log for each field on the list;  also adds minimum and maximum lines to
the trace log for each field on the list for which Store min and max is set; with no list, adds a line for all
appropriate fields
q Open value window

opens a value window for each field on the list; with no list, opens a window for all fields with
whatever limit the operating system puts on the number of open windows

q Open values list

opens a values list containing the value for each field on the list; with no list, opens a values list for all
fields, up to the operating system limit on the number of open windows

(cid:73)(cid:32) There is one values list for each file format, so if more than one field name from a

particular file format appears in the list, Omnis displays only one values list for that file
format.

Set break calculation sets up the calculation for the field breakpoint (see above).

All the procedure commands which deal with menus will also handle the debugger Options menu.  This
means that you can install it, disable it, enable it, and so on. Moreover, the Call procedure command
executes commands from this menu.

