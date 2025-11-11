Debugging Options

The debugger Options menu appears with the
other debugger menus and is also a hierarchical
menu on the Design menu.

q Debug Next Event

stops at the first line of a procedure executed
for an enter-data event with a control
procedure (a field procedure, a window control
procedure, a library control procedure, or a
timer procedure).

(cid:73)(cid:32) This option is not saved with
other debugger options and
defaults to off whenever Omnis is
started.

q Trace All Procedures

sets trace mode permanently on

q Open Unused Debug Window

opens an empty debugger window with no associated format or procedure; you can use this to start a
trace or to prevent changes to a current format in another debugger window

q Open Trace Log

opens the trace log window or brings it to the top

q Open Active Fields List

opens a window that lists the names and values of fields marked as active, that have a breakpoint, or for
which the debugger is monitoring for minimum and maximum values

q Open Editions

opens a list which displays all the publishers and subscribers for the library (Macintosh only)

q Disable Debugger At Errors

stops Omnis from breaking into the debugger on program errors; this is what an end user of the
application would see

q Disable Debugger Procedure Commands

deactivates any debugger commands in the procedures (see below)

q Disable Stop Key And Button

disables the Stop button and speeds up procedure execution by turning off the continual checks made
for a stop command

q Default To Show Debug Menus

causes any newly opened procedure design screens to open with the debug menus visible

q Default To Read-only mode

causes any newly opened procedure design screens to open with the debug menus visible and in read-
only mode

q Save Debugger Options

saves all the option settings in a table format called #DEBUG (except for Debug On Next Event and
Trace All Procedures) together with the maximum number of lines in the trace log; when you load the
library, these options apply

