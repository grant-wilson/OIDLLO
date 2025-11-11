# Modifying Windows

## The Windows Modify Menu

Having created a form, now what? You use the Modify menu for windows and the window tools palette to change the appearance of the window. The Modify menu appears when you make a design window active.

### Open Window

Toggles between the design and open window.

An open window is the window as it appears to the user, a fully functional window with fields capable of accepting data entry and procedures that function as required. A design window is a version of the open window that shows the design features of the window. Fields show the field names, and you have full access to the Design, Modify, and Arrange menus when the current window is a design window. The **Open Window** menu item toggles between these two, as does the `Ctrl/Cmnd-W` shortcut key.

### Save

Saves the current window.

### Revert to Saved

Changes the window back to its previously saved state.

### Window

Brings the design screen for the current window to the front (`Ctrl/Cmnd-W` does the same thing if the open window is active).

### Field List

Displays a list of all the fields the current window uses.

### Procedures

Opens the procedure editor for the current window.

If you click on a field and select **Procedures**, the procedure editor opens on the procedure for that field. If you click on the background and select **Procedures**, the procedure editor opens on procedure 0.

### Tools To Top

Brings the tools palette to the top.

### Show Rulers

Displays a ruler at the top and to the left of the window.

The ruler is in inches or centimeters, depending on the window attribute setting (see below). You can toggle the measure by `Alt-clicking/Option-clicking` in the box where the two rulers join in the upper left corner of the window. The ruler displays a hairline at the current cursor position so you know exactly where you are positioning an object in the window. You can set the origin of the ruler by clicking in the top left-hand box where the rulers join and dragging down into the window; you'll see the rulers scroll as you drag around. The rulers have a minimum of -12 inches (-30 cms) and a maximum of 43.5 inches (177 cms).

### Window Attributes

Opens a dialog with the various window attributes (see below).

### Reorder Fields

Reorder and renumber the currently selected fields.

When you create a field, Omnis assigns a field number to it automatically. The field numbers in a window determine the tabbing order as you tab through the fields.

### Set Background Color

Sets the window background color and fill pattern to the current selections on the tool palette.

### Print Field List

Prints a complete list of fields on the window to the current report destination.

### Print Fields and Procedures

Prints a complete list of the fields on the window and their associated procedures to the current report destination.

### Modify Tools

Opens the Modify Toolgroup dialog that lets you modify the tool group associated with this window. See the section in Developing Client/Server Applications in Omnis on the tool group editor.

### Show Field Numbers

Toggles between showing or hiding the field numbers of all the fields on the window.

### Show Text Boundaries

Toggles between showing or hiding the text boundaries on the design screen.

### Show Windows Actual Size

Toggles the current design window between the default design window size and the actual window size.

Sometimes you may need to design a window that is bigger than the screen on which you work will display. When you deselect this toggle item, the window displays a faint rectangle on the screen to indicate the actual size of the opened window and displays scroll bars to move the image around, even if the actual window has no scroll bars. You can size the bounding rectangle by dragging its bottom, right-hand corner.