# Refreshing

You use the Refresh pushbutton when you have made changes to the current library, or have opened other libraries and want to bring the Format Browser up to date. You can refresh both the Open Libraries list and the format list (click on the pushbutton) or each list separately (Option/Alt-click for the Open Libraries list or Shift-click for the format list).

# The VCS

See Version Control for more detail on using the VCS. The Check In pushbutton lets you check a format into the version control system.

# Working with Libraries

The library list on the left of the Format Browser contains all the open libraries. The pushbuttons above that pane of the Format Browser let you open a library, close a library, create a new library, and set the design library.

## The Design Library

The design library is the library in the list to which most of your actions apply (see the discussion in The File Menu section above). An asterisk appears to the left of the library name to indicate the design library. By default, Omnis makes the first library you open (aside from the extension libraries from the Omnis extensions directory or folder) the design library. You can make any library the design library by selecting the library and clicking the Set Design Library pushbutton or by double-clicking the library name.

> **Note:** When the Omnis Workbench opens a library, it by default does not run the `STARTUP/0` procedure of that library. To force the Workbench to run the `STARTUP/0` procedure:
> - Press Option/Alt and click on the Open Library pushbutton

You can set a Development Shell preference to control this behavior as well; see the section on Preferences above.

If you are closing the design library, Omnis makes the first library in the list other than extension libraries the design library. If no such libraries are available, Omnis sets the last extension library to be the design library.

## Creating a New Library

You create a new library with the Create New Library pushbutton. The Create New Library dialog box appears.

- Type a name for the library in the text entry box and click OK/Save

The General Options dialog box appears. Check the boxes on the dialog to set the fonts tables and preferences for the new library.