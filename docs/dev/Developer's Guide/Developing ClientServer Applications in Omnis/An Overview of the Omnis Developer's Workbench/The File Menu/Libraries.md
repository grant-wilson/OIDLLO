# The File Menu

The File menu lets you control various aspects of Omnis relating to files. You can also change the current Omnis data file through this menu; see the Omnis Data Files appendix. This menu also has the Password item, which lets you set a password for a library; see the section on library security below.

## Libraries

There are several menu items on the File menu that let you manage libraries. You can:

- Create a new library
- Open an existing library
- Close the current library
- Save the current library
- Copy the current library

### Creating a New Library

To create a new library, select the **New Library** menu item.

- Enter the name of the new library in the Name box of the Create New Library dialog, and click OK

### Opening an Existing Library

To open a library that already exists, select the **Open Library** menu item or press the Open Library pushbutton on the tool bar. An Open Library dialog box opens that displays the libraries in the current directory.

- Double-click on the name of the library you want to open

If you built the library under a previous version of Omnis, Omnis may need to convert it to the current library format; it will prompt you whether you want to convert the library. For converting libraries from versions before Omnis 7, see the appendix Converting Previous Omnis Applications.

The hierarchical menu for Open Library also displays a list of up to ten libraries. These are libraries you have previously opened. When you Quit, Omnis saves these libraries. Choosing the library from this menu opens the library. If Omnis can't find the library, it prompts you whether to find it using a standard Select library to open dialog as above.

> **Note:** You can remove a library from the list by holding down Cmnd/Ctrl while you choose the item. You can load the library without running `STARTUP/0` by holding down Alt/Option when you choose the item.

### Closing a Library

Closing the design library with the **Close Library** menu item or pushbutton saves any changes to open formats, removes the formats from memory and redraws a new menu bar with only the File and Edit menus enabled. Extension libraries are unaffected.

### Saving a Library

Omnis automatically saves design changes in the library file as you close each design window. You can update all the objects at once by selecting the **Save Library** menu item.

### Copying a Library

If you want to create a new library file as a copy of the design library, you can select the **Save A Copy As** menu item. Omnis displays a standard Create file dialog. Pressing OK saves all your current changes and copies the library on a block by block basis to the new library file. The design library does not change.