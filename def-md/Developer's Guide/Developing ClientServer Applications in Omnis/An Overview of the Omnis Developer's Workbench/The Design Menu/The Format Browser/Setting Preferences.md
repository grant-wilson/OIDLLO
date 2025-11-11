Setting Preferences

The Format Browser is the key component of the Development Shell, which also contains the Tools and
File menus and the Workbench Design menu and their components.

Refresh button

Preferences
button

VCS Check In
button

library
buttons

object-
specific
controls

object creation
buttons

object
management
buttons

format object list

open libraries list

You use the Preferences pushbutton to set various options relating to the Development Shell. Click on this
pushbutton to display the Development Shell Preferences window.  This window has the following
options:
q To load the Development Shell automatically (the default) or not or to prompt
q To modify or execute the format object when you double-click it, and whether to keep the Format

Browser open or not after double-clicking an object

q To run the STARTUP/0 procedure or not when you open a library

q To show or hide the system libraries (DSHELL.LBR, SSHELL.LBR), which simplifies your Format
Browser display and removes references to Development Shell objects from other places as well
q To hide the internal procedure peeker code by limiting its operation to the shell libraries or to extend it

to all libraries

(cid:73)(cid:32) The Procedure Peeker is a debugging aid that lets you position the mouse over an object on
an open, runtime window, press Shift-Alt-key or Shift-Option-key (where key is any key),
and get the procedure behind the object.  This can interfere with your debugging of your
procedures if you extend it to all libraries, as it moves the debugger into the peeker code in
a library control procedure that attaches itself to your library control procedures.  You
should generally leave this limited to shell libraries.

The Show Help Bar toggle switch lets you display an automatic help bar at the bottom of the screen that
displays a message about an object when you pass the cursor over it.

