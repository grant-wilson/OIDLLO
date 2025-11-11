# External Format Objects

An external format object is an object marked specifically in a library as external, meaning that other libraries can refer to the object by name. You refer to an external object in another library by prefixing the object name with the library name.

The built-in Format Browser displays external formats with both the library name and the object name.

To make an object external, you make the library to which the object belongs into the design library, open the **Library File Tools** menu item in Utilities and use the **External** pushbutton. Please refer to Chapter 11 for further information.

# The Make Menu

The Make menu lets you quickly build windows, reports, and menus. You build windows and reports from file format objects and menus from window and report objects.

## Make Window Format

The **Design >> Make >> Window Format** menu item prompts you for a file format, then creates a new window based on the fields in the file format object. You can either choose from a list of file formats in the design library, or you can create a new file format.

Omnis creates the window format by prefixing `W_` to the file format name. It generates text labels for the window details from the field names, converting underscores to spaces and capitalizing the words.

Clicking on **Create** displays the Window attributes window. You can change the various window attributes as usual (see Building Windows), and you can also change the field names and buttons in the simulated window.

## Make Report Format

The **Design >> Make >> Report Format** menu item also prompts for a file format. Clicking on the **Create** pushbutton displays the Report attributes window.

You can choose either a **Detailed report** or **Summary report** by clicking a radio button. You can enter a new format name, set various style characteristics and text options, and see a simulated report page in the window. Clicking on **OK** generates the report object.

## Make Menu Format

The **Design >> Make >> Menu Format** menu item displays the Make menu format window. This window lets you select a set of windows and reports, then generate a simple menu object that opens the windows and runs the reports. You can change the menu title and the name of the format. The window displays the menu. Clicking on **OK** generates the menu object.