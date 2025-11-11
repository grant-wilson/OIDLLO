In addition to the field procedure, you also have a table procedure.  Tables are fields in a window that
contain other fields; hence, a field event affects two fields and runs two field procedures.

As well as the window control procedure, you can have a library control procedure run for every turn of the
event loop for your library plus a set of global control procedures run for all fields in the application or
when an event occurs that doesn’t relate to a field.

(cid:83)(cid:32) Although this gives you a powerful way of controlling virtually everything that happens in

your system, it is also a way to slow down your application drastically if you try to do too
much, since every turn of the loop executes these procedures.

You can also skip over the rest of the loop with a Do not pass event or Quit to enter data command, which
tells Omnis to proceed directly to performing the default action.  For example, under certain circumstances,
the field procedure can tell Omnis to skip the rest of the loop because you know you will run those
procedures after processing another field.

(cid:112)(cid:32) In many situations this can speed up your application a great deal by removing a large

portion of each turn of the event loop for local event processing.

Client Objects

Events give you control over what's happening in a client application, while the client objects provide the
structure within which everything happens.  Omnis provides a broad range of client objects for you to use in

menu bar

title

left tool bar

top tool bar

right tool bar

bottom tool bar

building your
application.  You
program in Omnis by
issuing the commands
available for each kind
of object.

The Omnis window is
the main window for the
Omnis system.  The
Omnis window has a
title, a menu bar, and
four tool bars (top,
bottom, left side, and
right side).  The menu
bar has the File and Edit
menus as well as the
Omnis design menus
and the custom menus
you install (see Building
Menus).  The tool bars
have groups of
pushbuttons (icons) that

execute menu or window procedures.  You can also have floating tool bars or palettes floating on the main
window.

There are several operations on the Omnis window:
q Change the window title
q Control minimization and maximization of the window
q Display an "About" window for the application

There are several objects that comprise the building blocks of an Omnis application.  Omnis commands
refer to the groups of key objects as formats—window formats and menu formats, for example—to
distinguish operations on the definitions of the objects rather than the objects themselves.  Reports and
searches are also formats.  There is also the file format, which represents the format of the data retrieved
from the server—the application data dictionary.  Where it doesn't need to distinguish definitions from
objects, this manual refers to formats as objects:  windows, menus, reports, and so on.

You can do several things to any format object:
q Create, modify, rename, copy, save, revert, print, or delete the object
q Build a list of formats of a specific type (window, report, menu, file format, or search)
q Set the object description
q Modify any procedures associated with the object
q Close one or all design screens for the object

The library is a collection of format objects stored as a file.
q Create, open, or close a library
q Prompt for a library path
q Set the current design library
q Set or clear the library control procedure (see the event loop above)
q Change the user password
q Modify the system tables (color map, font table, and so on)

File format objects are table definitions in the client data dictionary.  Each file format has a set of data fields
of the various Omnis data types (numbers, characters, Booleans, dates, times, pictures, lists, item references,
sequences, and binary).
q Build a list of field names in a file format
q Create a file format from a SQL table
q Map file format fields to a SQL statement
q Set file format as memory only

Menu objects lay out a menu as a sequence of menu items.  The Omnis menu bar is the series of menus on
the main Omnis window.  Menus have a set of procedures, a textual display format accessible when you
install a menu on the menu bar, and a tool group accessible when you install it into a tool bar. You don't
need to install the menu to install a tool group, so you can have menu objects represented graphically by a
set of pushbuttons on a tool bar instead of or in addition to a textual menu.  See the section titled Tool Bars
below for details.

Menu and window objects contain all the procedures in your application.  No other kind of object has
procedures.
q Build, install, and remove the menu
q Build a list of installed menu items
q Pop up the menu
q Popup menu from list
q Enable and disable all menus or particular lines
q Place a check mark on a line or remove it

q Replace the standard File, Edit, and Design menus

Window objects contain fields and act as a key interface object in the system.  Windows have a graphical
format (a set of fields and background objects), a set of procedures, and a tool group containing a set of
pushbuttons (icons) which becomes accessible when you install the group in a tool bar.  See the tool bar and
tool group objects below.

Menu and window objects contain all the procedures in your application.  No other kind of object has
procedures.
q Create the window from a file format
q Open, close, or redraw a window
q Close the top, other, or all windows
q Store a window
q Build a list of the open windows
q Set or clear the window control procedure
q Set the top window title

Field objects contain data and serve as the conduit for user input into the application.
q Calculate field values
q Hide, show, or redraw numbered or named fields
q Enable or disable fields
q Clear range of fields

Graph objects are business graphs and charts based on views.  Each graph comprises a series of objects such
as lines, risers, and so on; each graph object has attributes such as, colors, fonts, and so on.
q Get the current attributes of the graph
q Set the current attributes of the graph
q Copy a graph to a picture field or destination
q Get the current selection graph

Tool bar objects are areas on the screen (top, bottom, left, and right sides of the desktop window) on which
you can position groups of pushbuttons (tool groups).
q Show or hide a tool bar

A tool group is a group of pushbuttons (icons), each of which corresponds to a menu or window procedure.
Each window or menu can install one tool group on one of the tool bars or as a floating group (a tool
palette).  From the perspective of the window or menu object, each has a set of procedures and a tool group
that can execute them.  You can execute any Omnis procedure from any pushbutton in any tool group.
q Install, remove, or redraw a tool group

Message objects are dialog boxes that display information and get pushbutton input from the user.
q Display an OK, Yes/No, or No/Yes message
q Display, redraw, or close a "working" message
q Sound a bell
q Display a help message

Report objects are formats that define an Omnis report.  A report is a more-or-less tabular display of data
with page formatting, headers and footers, column headings, totals, and subtotals.  You can direct report
output to a number of "printer" destinations, including the screen, a printer, the clipboard, or external
channels such as DDE, OLE, or Publish and Subscribe.
q Create the report from a file format
q Set or prompt the user for a report name
q Select the printer destination
q Prompt for and set Omnis to use the current page setup for other reports
q Print a record in the report
q Transmit special text to printer
q Set report margins, spacing, labels, lines per page, and page width
q Set multiple record sections for a record

q Prompt for report parameters
q Set the printer destination
q Store report orientation (landscape or portrait)

Events are actions taken through the user interface, such as mouse clicks, clicks on OK buttons, or pushing
the tab key.  You can queue events in the event queue, and you can set the next action to take in the event
loop.
q Queue an event
q Set the next action in the event loop
q Skip the rest of the current pass of the event loop

The Clipboard is the area of memory available for transferring data between or within applications.
q Copy or cut to clipboard
q Paste from clipboard
q Clear the clipboard
q Test the clipboard

You can export Omnis data to a file through a report, and you can import data into Omnis from different
kinds of files.
q Set export type
q Enclose exported text in quotes
q Translate input or output using character maps
q Prompt for and set import file name
q Prepare the current record buffer for an import
q Import a record from or close import file

The Search can subset an Omnis data file or a list.  Usually you will use SQL to perform most searching
functions on server data.
q Prompt for, set, reinitialize, or clear search
q Set search as calculation
q Test data with search format

Sort fields let you sort a list or data file.  For server data, you will usually use SQL to sort the data.
q Prompt for, set, or clear sort fields

