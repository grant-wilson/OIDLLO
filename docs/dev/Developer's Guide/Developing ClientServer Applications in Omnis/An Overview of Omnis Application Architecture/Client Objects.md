# Event Loop and Client Objects

In addition to the field procedure, you also have a table procedure. Tables are fields in a window that contain other fields; hence, a field event affects two fields and runs two field procedures.

As well as the window control procedure, you can have a library control procedure run for every turn of the event loop for your library plus a set of global control procedures run for all fields in the application or when an event occurs that doesn't relate to a field.

> ⚠️ Although this gives you a powerful way of controlling virtually everything that happens in your system, it is also a way to slow down your application drastically if you try to do too much, since every turn of the loop executes these procedures.

You can also skip over the rest of the loop with a `Do not pass event` or `Quit to enter data` command, which tells Omnis to proceed directly to performing the default action. For example, under certain circumstances, the field procedure can tell Omnis to skip the rest of the loop because you know you will run those procedures after processing another field.

> 💡 In many situations this can speed up your application a great deal by removing a large portion of each turn of the event loop for local event processing.

## Client Objects

Events give you control over what's happening in a client application, while the client objects provide the structure within which everything happens. Omnis provides a broad range of client objects for you to use in building your application. You program in Omnis by issuing the commands available for each kind of object.

### The Omnis Window

The Omnis window is the main window for the Omnis system. The Omnis window has a title, a menu bar, and four tool bars (top, bottom, left side, and right side). The menu bar has the File and Edit menus as well as the Omnis design menus and the custom menus you install (see Building Menus). The tool bars have groups of pushbuttons (icons) that execute menu or window procedures. You can also have floating tool bars or palettes floating on the main window.

**Components:**
- Title
- Menu bar
- Left tool bar
- Top tool bar
- Right tool bar
- Bottom tool bar

**Available Operations:**
- Change the window title
- Control minimization and maximization of the window
- Display an "About" window for the application

### Format Objects

There are several objects that comprise the building blocks of an Omnis application. Omnis commands refer to the groups of key objects as formats—window formats and menu formats, for example—to distinguish operations on the definitions of the objects rather than the objects themselves. Reports and searches are also formats. There is also the file format, which represents the format of the data retrieved from the server—the application data dictionary. Where it doesn't need to distinguish definitions from objects, this manual refers to formats as objects: windows, menus, reports, and so on.

**Operations on Format Objects:**
- Create, modify, rename, copy, save, revert, print, or delete the object
- Build a list of formats of a specific type (window, report, menu, file format, or search)
- Set the object description
- Modify any procedures associated with the object
- Close one or all design screens for the object

### Library Objects

The library is a collection of format objects stored as a file.

**Available Operations:**
- Create, open, or close a library
- Prompt for a library path
- Set the current design library
- Set or clear the library control procedure (see the event loop above)
- Change the user password
- Modify the system tables (color map, font table, and so on)

### File Format Objects

File format objects are table definitions in the client data dictionary. Each file format has a set of data fields of the various Omnis data types (numbers, characters, Booleans, dates, times, pictures, lists, item references, sequences, and binary).

**Available Operations:**
- Build a list of field names in a file format
- Create a file format from a SQL table
- Map file format fields to a SQL statement
- Set file format as memory only

### Menu Objects

Menu objects lay out a menu as a sequence of menu items. The Omnis menu bar is the series of menus on the main Omnis window. Menus have a set of procedures, a textual display format accessible when you install a menu on the menu bar, and a tool group accessible when you install it into a tool bar. You don't need to install the menu to install a tool group, so you can have menu objects represented graphically by a set of pushbuttons on a tool bar instead of or in addition to a textual menu. See the section titled Tool Bars below for details.

> **Note:** Menu and window objects contain all the procedures in your application. No other kind of object has procedures.

**Available Operations:**
- Build, install, and remove the menu
- Build a list of installed menu items
- Pop up the menu
- Popup menu from list
- Enable and disable all menus or particular lines
- Place a check mark on a line or remove it
- Replace the standard File, Edit, and Design menus

### Window Objects

Window objects contain fields and act as a key interface object in the system. Windows have a graphical format (a set of fields and background objects), a set of procedures, and a tool group containing a set of pushbuttons (icons) which becomes accessible when you install the group in a tool bar. See the tool bar and tool group objects below.

> **Note:** Menu and window objects contain all the procedures in your application. No other kind of object has procedures.

**Available Operations:**
- Create the window from a file format
- Open, close, or redraw a window
- Close the top, other, or all windows
- Store a window
- Build a list of the open windows
- Set or clear the window control procedure
- Set the top window title

### Field Objects

Field objects contain data and serve as the conduit for user input into the application.

**Available Operations:**
- Calculate field values
- Hide, show, or redraw numbered or named fields
- Enable or disable fields
- Clear range of fields

### Graph Objects

Graph objects are business graphs and charts based on views. Each graph comprises a series of objects such as lines, risers, and so on; each graph object has attributes such as, colors, fonts, and so on.

**Available Operations:**
- Get the current attributes of the graph
- Set the current attributes of the graph
- Copy a graph to a picture field or destination
- Get the current selection graph

### Tool Bar Objects

Tool bar objects are areas on the screen (top, bottom, left, and right sides of the desktop window) on which you can position groups of pushbuttons (tool groups).

**Available Operations:**
- Show or hide a tool bar

### Tool Group Objects

A tool group is a group of pushbuttons (icons), each of which corresponds to a menu or window procedure. Each window or menu can install one tool group on one of the tool bars or as a floating group (a tool palette). From the perspective of the window or menu object, each has a set of procedures and a tool group that can execute them. You can execute any Omnis procedure from any pushbutton in any tool group.

**Available Operations:**
- Install, remove, or redraw a tool group

### Message Objects

Message objects are dialog boxes that display information and get pushbutton input from the user.

**Available Operations:**
- Display an OK, Yes/No, or No/Yes message
- Display, redraw, or close a "working" message
- Sound a bell
- Display a help message

### Report Objects

Report objects are formats that define an Omnis report. A report is a more-or-less tabular display of data with page formatting, headers and footers, column headings, totals, and subtotals. You can direct report output to a number of "printer" destinations, including the screen, a printer, the clipboard, or external channels such as DDE, OLE, or Publish and Subscribe.

**Available Operations:**
- Create the report from a file format
- Set or prompt the user for a report name
- Select the printer destination
- Prompt for and set Omnis to use the current page setup for other reports
- Print a record in the report
- Transmit special text to printer
- Set report margins, spacing, labels, lines per page, and page width
- Set multiple record sections for a record
- Prompt for report parameters
- Set the printer destination
- Store report orientation (landscape or portrait)

### Event Objects

Events are actions taken through the user interface, such as mouse clicks, clicks on OK buttons, or pushing the tab key. You can queue events in the event queue, and you can set the next action to take in the event loop.

**Available Operations:**
- Queue an event
- Set the next action in the event loop
- Skip the rest of the current pass of the event loop

### Clipboard

The Clipboard is the area of memory available for transferring data between or within applications.

**Available Operations:**
- Copy or cut to clipboard
- Paste from clipboard
- Clear the clipboard
- Test the clipboard

### Import and Export

You can export Omnis data to a file through a report, and you can import data into Omnis from different kinds of files.

**Available Operations:**
- Set export type
- Enclose exported text in quotes
- Translate input or output using character maps
- Prompt for and set import file name
- Prepare the current record buffer for an import
- Import a record from or close import file

### Search Objects

The Search can subset an Omnis data file or a list. Usually you will use SQL to perform most searching functions on server data.

**Available Operations:**
- Prompt for, set, reinitialize, or clear search
- Set search as calculation
- Test data with search format

### Sort Fields

Sort fields let you sort a list or data file. For server data, you will usually use SQL to sort the data.

**Available Operations:**
- Prompt for, set, or clear sort fields