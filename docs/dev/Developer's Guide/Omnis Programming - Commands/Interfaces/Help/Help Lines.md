# Help System

## Context-Sensitive Help Cursor

You can access help using a special help cursor:

**Windows:**
- Press `Shift-F1`

**Macintosh:**
- Press `Cmd-Shift-?`

The cursor changes into a question mark.

To use the help cursor:
1. Point the mouse at the area on the screen you are interested in
2. Click

Omnis opens the help system with the appropriate topic.

### Help Cursor Behavior

- Clicking on one of the commands in the command list opens the help topic for the selected command
- Clicking on a design screen displays the index page for the appropriate format

## Help Lines

The context-sensitive help system is the first form of help available in Omnis. The second is the display of help lines in a help bar.

The IBM standard for user interface design specifies that there be a status line on the bottom of the screen that shows help. Most applications now use a status line to display short messages for menu lines and objects as you select them with the mouse or keyboard.

### Enabling Help Lines

Help lines for objects on Omnis windows (both built-in and user-defined) can be displayed along the bottom line of the screen when the following conditions are met:

1. The help data file is placed in the Omnis directory or folder (or in the `\WINDOWS` directory)
2. The help bar is enabled using the Help Options dialog (accessed via **File >> Omnis Preferences >> Help Options**)

### How Help Lines Work

When Omnis installs the Design menu and you pass the mouse over an object such as a menu line or a window object, Omnis generates a unique help reference number and uses this number to look up a string from the help data file.

**Example:** When you choose the menu item **Format Browser** in the Design menu, Omnis internally generates the help code `M1500`.

The help code is the first indexed field in the file format `HELPFILE`. Omnis uses it to find an exact match and retrieve the second field, the help string, from the data file. Omnis then displays the help string along the bottom of the window.

**Help bar with code and message**