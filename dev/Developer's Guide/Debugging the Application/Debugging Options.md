# Debugging Options

The debugger Options menu appears with the other debugger menus and is also a hierarchical menu on the Design menu.

## Debug Next Event

Stops at the first line of a procedure executed for an enter-data event with a control procedure (a field procedure, a window control procedure, a library control procedure, or a timer procedure).

**Note:** This option is not saved with other debugger options and defaults to off whenever Omnis is started.

## Trace All Procedures

Sets trace mode permanently on.

## Open Unused Debug Window

Opens an empty debugger window with no associated format or procedure. You can use this to start a trace or to prevent changes to a current format in another debugger window.

## Open Trace Log

Opens the trace log window or brings it to the top.

## Open Active Fields List

Opens a window that lists the names and values of fields marked as active, that have a breakpoint, or for which the debugger is monitoring for minimum and maximum values.

## Open Editions

Opens a list which displays all the publishers and subscribers for the library (Macintosh only).

## Disable Debugger At Errors

Stops Omnis from breaking into the debugger on program errors. This is what an end user of the application would see.

## Disable Debugger Procedure Commands

Deactivates any debugger commands in the procedures.

## Disable Stop Key And Button

Disables the Stop button and speeds up procedure execution by turning off the continual checks made for a stop command.

## Default To Show Debug Menus

Causes any newly opened procedure design screens to open with the debug menus visible.

## Default To Read-only Mode

Causes any newly opened procedure design screens to open with the debug menus visible and in read-only mode.

## Save Debugger Options

Saves all the option settings in a table format called `#DEBUG` (except for Debug On Next Event and Trace All Procedures) together with the maximum number of lines in the trace log. When you load the library, these options apply.