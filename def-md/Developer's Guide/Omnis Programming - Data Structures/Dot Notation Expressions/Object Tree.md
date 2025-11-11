Open Tool Bar
The tool bar is an area of the Omnis main window.  There are four tool bars:
left, right, top, and bottom.  Each tool bar has the following attributes:
q Whether the tool bar is visible ($visible)
q Whether the user can drop a tool group into the tool bar ($allowdrop)
q The set of tool groups currently in the tool bar ($groups)
q Whether to display the controls with text ($showtext)

Object Tree

Open Tool Bar

$allowdrop
$groups

$showtext
$visible

This section shows how Omnis objects relate to one another as objects:  which objects contain which other
objects.  This tree is the basis for the dot notation string, which shows a path through the tree.  Using the
object tree in conjunction with the attribute tree shows you how to refer to any attribute of any object using
the dot notation.

(cid:112)(cid:32) Use the attribute tree to understand the nature of the objects and their attributes; use the

object tree to figure out how to get to a specific object once you’ve decided what you want
to do.  Once you’ve located an object in the object tree, refer back to the attribute tree to
see what the attributes for that type of object are (each object has the type associated with it
in the object tree representation below).

This section breaks the attribute tree up into several diagrams for clarity instead of trying to show the whole
tree at once.  The diagram starts with the single instance of the root type, $root.  All the diagrams show the
$root object.  The next level shows a set of objects that are attributes of the root object:  $hashvars,
$hashvardefs, $libs, and so on.  For brevity, the diagram does not show simple Boolean or data-valued
attributes, only groups and object-valued attributes.  Each successive level shows another layer of objects.

Each box in a tree diagram gives an attribute name and its data type in parentheses and italics.  If the
attribute is a group, the box is a double box; if it is a single-valued attribute, the box is a single box.  When
you refer to an item in a group, you do it with the name ($name) of the item as a string (see below for an
example); the diagram shows this part of the dot notation in the tree using bold face in a two-dimensional
box instead of a three-dimensional box.  At various places the tree recurses on itself; a comment in plain
text refers you to another part of the tree.
(cid:73)(cid:32) All objects have the standard attribute $group that returns the group object to which the
object belongs, if any.  The diagrams omit this attribute for brevity.  Every time you see a
group item name in bold face, you can use $group as an attribute of that item to get the
group object.

You form a dot notation expression by tracing a path through this tree, separating the levels of the tree with
dots.  For example, to refer to a particular window title, you might start at $root and get the title this way:

$root.$libs.Tour Library.$windows.wAgentEntry.$head.$title

Looking at the tree, you can see the $libs attribute of $root has the type (<Library>), indicating a group of
libraries.  “Tour Library” is the library name that identifies the group item you want.  That library has a
$windows attribute, which has the type (<Window>), indicating a group of windows.  You pick the window

you want and supply the name “wAgentEntry”.  The title of the window is in the window header, so you
need the $head attribute (of type Window Header) followed by the $title attribute, which doesn’t appear in
the tree since it is a simple character value, not an object.

(cid:112)(cid:32) You can use The Attribute Inspector discussed in Chapter 1 above to see the entire object
tree.  You can navigate through the tree, get the full dot notation expression for any object
($fullname), and cut it to the clipboard for pasting into an expression.

These root variables
provide the list of
variables you find in
the Field names
window (F9/Cmnd-9):
hash variables, local
variables, format
variables, library
variables, and
constants.  The $libs
group supplies you
with all information
about the libraries you
have open in Omnis.
You identify the library
with a name.  Each
library has a set of
library variables and
variable definitions, a
set of library
preferences, and a
control procedure.

$root (Root)

$hashvars
(Value)

$hashvardefs
(Variable)

$lvars (Value)

$fvars (Value)

$libvars (Value)

$constants
(Value)

$libs (Value)

library name

$libvars (Value)

$libvardefs
(Variable)

$prefs (Library
Preferences)

$controlproc
(Procedure)

$root (Root)

file format name

$files (File
Format)

The next section of the tree shows the different formats in the library.  You can get to any window, report,
file format, search, or  menu definition through the variables below.  You can also see all the formats at
once with $formats.
(cid:73)(cid:32) $windows gives you all the window definitions; see $root.$winds for open windows.
The first group is
the group of file
formats.  File
formats are part of
a library that you
can get through
$lib.  File formats
contain a file
format header
($head) and a file
format data
header
($datahead) with
information about
the data file
associated with the file format, along with a set of values ($vals) and a set of file format fields ($objs).

$datahead (File Format
Data Header)

$head (File
Format Header)

$conns (Data
File)

$indexes (Index)

$vals (Value)

$lib (Library)

$objs (Field)

See
$root.$libs.library
name

The next group is
the group of
windows
(definitions, not
open windows).
The first group of
attributes details
the format
variables and their
definitions.  The
library is the
library that
contains the
window.  The
window header
contains a detailed
set of attributes for
each window and
includes the
window
initialization
procedure ($proc).

$root (Root)

$windows
(Window)

window name

$fvars (Value)

$fvardefs
(Variable)

$datahead (File Format
Data Header)

$lib (Library)

$head (Window
Header)

See
$root.$libs.library
name

$indexes (Index)

$procs
(Procedure)

$conns (Data
File)

$objs (Window
Detail)

$bobjs (Background
Details)

$toolgroup (Tool
Group)

See the details in
the following
diagram

See the details in
the following
diagram

There is a set of procedures associated with the window ($procs).  The set of details ($objs) contains the
many different types of window details, whose attributes depend on the type of detail (see the diagram
below).  There is also a set of background details ($bobjs).

The $windows attributes are
the various attributes from
window details of all sorts that
connect to objects of other
types.  This includes the
procedure associated with a
field ($proc), the format detail
to which the detail belongs
($obj), the format to which the
detail belongs ($format), the
library to which the detail
belongs ($lib),  and the various
components of the table detail.
There are many other attributes
that give the contents and
status of the various types of
detail; see the Attribute Tree in
the last section for lists.

$windows  (Window )

$proc  (Procedure)

See
$root.$libs.library
name above

See
$root.$windows.window
name.$objs

$obj  (Format Detail)

$format  (Format)

$lib  (Library)

$tabhobjs  (Window Detail)

$tabcobjs  (Window Detail)

$tabrobjs  (Window Detail)

$tabhbobjs  (Background
Detail)

$tabcbobjs  (Background
Detail)

$tabrbobjs  (Background
Detail)

$vertdividers  (Table
Divider)

$horzdividers  (Table
Divider)

The tool group
contains the
format to which
the group belongs
($format) with all
the attributes of a
procedural format,
a set of tool group
controls
($controls), each
of which contains
an icon id (for
buttons), a control
list (for dropdown
lists), and a
procedure to
execute.

$toolgroup (Tool Group)

$format (Procedural
Format)

See
$root.$libs.library
name above

$lib (Library)

$fvars (Value)

$fvardefs (Variable)

$procs (Procedure)

$toolgroup (Tool Group)

$controls (Tool Group
Control)

tool group control name

$controlcallproc
(Procedure)

$controllist (List)

See
$root.$libs.library
name above

$sorts (Sort Field)

See
$root.$libs.library
name above

menu name

report name

$root (Root)

$lib (Library)

$objs (Report Detail)

$head (Report Header)

$menus (Menu Format)

$reports (Report Format)

Reports have the
library to which
they belong ($lib),
report headers
($head), with sort
fields ($sorts) and a
group of report
detail ($objs).
Report details do
not refer to any
other objects.
Menus have the
library ($lib),
format variables
($fvars and $fdefs),
and a list of
procedures
($procs).  Searches
have just the library
($lib).  Finally, the
group of all formats
combined lists the format variables ($fvars and $fvardefs).  You can access any of the attributes for a
particular format if you know what kind of format it is.

$searches (Search
Format)

$formats (Menu Format)

$fvardefs (Variable)

$fvardefs (Variable)

$procs (Procedure)

$fvars (Value)

$fvars (Value)

search name

$lib (Library)

$lib (Library)

$lib (Library)

format name

See
$root.$libs.library
name above

See
$root.$libs.library
name above

The $datas group
identifies the set of
open data files.

The $winds group
identifies the set of
open windows.

The rest of the
attributes are single-
item attributes that
hold a specific
object:  the Omnis
preferences, the
current Omnis
modes, the current
objects, the top
window, and the
design library.

$root (Root)

$datas (Data File)

data file name

$lib (Library)

See
$root.$libs.library
name above

$clib (Library)

$dlib (Library)

$libs (Library)

$slots (Data File Slot)

$segments (Data File
Segment)

$root (Root)

$winds (Open Window)

open window name

$format (Window Format)

See $root.$libs.library
name.$windows.window
name.$objs for attributes

$controlproc (Procedure)

$objs (Open Window
Detail)

$bobjs (Background
Detail)

