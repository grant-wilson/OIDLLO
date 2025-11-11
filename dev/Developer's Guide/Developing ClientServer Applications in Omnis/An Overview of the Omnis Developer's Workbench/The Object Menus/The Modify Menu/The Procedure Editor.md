# The Procedure Editor

The procedure editor is a window, titled with the name of the object, that lets you add procedures to a window or menu object. An Omnis procedure is a collection of Omnis commands doing everything from defining variables to controlling events and process flow to connecting to a server and sending it SQL statements.

## Accessing the Procedure Editor

You can get to the procedure editor in several ways:

- By choosing the **Procedures** menu item on a window or menu object Modify menu
- By pressing the **F5/Cmnd-5** key when modifying a window
- By clicking on the Workbench **Modify Procedures** pushbutton after selecting a window object in the Workbench object list
- By Shift-clicking on an item in one of your installed menus
- By clicking on the name in the **Recent Formats** menu on the Design menu

## Modify Menu Options

The Modify menu for procedures has the following menu items (in addition to the ones from the window or menu Modify menu):

- **Execute Procedure** - run the procedure
- **Show Command Palette** - toggles the presence of the command list and command parameters area
- **Show Procedure Names** - toggles whether to display the procedure names area (widens editing size of the procedure definition area)
- **Print Selected Procedures** - prints the selected procedures
- **Print All Procedures** - prints all procedures on the window or menu
- **Remove Unused Variables** - scans all the procedures for the object and removes any format or local variable declarations not used in the body of the procedure; holding down the Shift key tells Omnis to prompt for removing library variables as well
- **Next Procedure Line** - inserts a new line below the current one and tabs to the command list for the next command
- **Insert Line** - inserts a new line above the current one or a blank line above the current procedure name in the procedure names area
- **Delete Line** - deletes the current line
- **Comment Lines** - the Comment Selected Lines choice changes the selected commands to comments; the Uncomment Selected Lines choice changes the commented lines to commands
- **Modify Specified Format** - open the design window for the object that the current procedure command references
- **Show Debug Menus** - toggles the debugging menus and buttons on and off in the procedure editor
- **Command Template** - copies the command displayed in the command template area to the current procedure line
- **Expand Entry Box** - displays a window for entering the command, expanding the area available to do so from the relatively small parameter entry boxes in the command parameters area
- **Freetype Entry** - toggles the editor between freetype and point-and-click entry modes, letting you either enter the procedure directly or through the command parameters area

## Procedure Entry Methods

You can enter a procedure in three ways:

- **Keyboard entry** - type in part of the command and fill in the blanks
- **Point-and-click entry** - point at a command and click to enter it into the procedure
- **Freetype entry** - type in the whole command from the keyboard

### Keyboard Entry

To enter a command from the keyboard, type in the first few characters for the command. Omnis jumps to the first matching command before you have completed entering the full command name. For example, for the command `End If`, type: `en`. 

You can use an asterisk to represent any characters in the command; for example, `o*w` finds `Open Window`. The **+** and **-** keys then find the next or previous match to the string, respectively. If you make a typing error, pressing the **Backspace** key clears the last character typed into the search string. The Template status bar displays the search string.

### Point-and-Click Entry

To enter a procedure using the point-and-click entry method:

1. Click on the required procedure name
2. Click on the required line of the procedure definition box (line one is selected by default)

The Command list on the bottom left lists the commands in their groups.

3. Double-click on the required command group, such as **Sessions and cursors**
4. Click once on the required command, such as `Declare cursor`

The command parameters box will now indicate the parameters required for the selected command by presenting the appropriate lists, entry boxes and check boxes.

5. Enter the parameters by clicking on the items in the displayed lists and entering any calculations, functions and text required by the command

> **Note:** In the procedure definition box, text appears within braces: `{ Do you want to delete [NAME]? }`. Options chosen by selecting check boxes appears in parentheses: `(Exact match)`.

Double-clicking or pressing the **Return** key when you select a command group expands the group, showing all commands in that group. You can then use the up and down arrow keys to choose a command within the expanded list.

### Freetype Entry

On the bottom right-hand side of the procedure listing, there is an icon that toggles the procedure editor in and out of freetype entry mode. This icon has the same function as the **Freetype/Point And Click Entry** item in the Modify menu.

In freetype entry mode, you can type the text of the commands as if you were using a text editor. As you enter each new line, Omnis compiles the text into a tokenized form suitable for storage in the procedure. As you type in the command, Omnis searches the list of available commands and displays the nearest match in the Template status bar. The template shown in the status bar includes the syntax for all the parameters required by the command.

If the text line is not an exact match for the command required and you select a new line, Omnis enters the line as a comment and you must correct the mistake before Omnis can remove the semicolon and retokenize the line.

In the popup menu on the right-hand side of the procedure editor, you will find a simple Find/Replace menu that is available in this mode as an alternative to the full **Find And Replace** option in the Design menu.