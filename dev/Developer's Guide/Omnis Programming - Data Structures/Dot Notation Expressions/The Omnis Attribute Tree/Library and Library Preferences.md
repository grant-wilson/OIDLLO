# Library and Library Preferences

The `$insertlist` method is a very fast way to build a list from a group of items. For example, if you want to display a list of file formats, you can build a list from the group of file formats (`$files`) in the library object with a single, very fast Calculate command.

## Library Object

Omnis libraries have attributes relating to the file containing the library and the set of objects the library contains.

### Library Attributes

- Whether the library is open in shared mode (`$shared`) or is locked (`$locked`)
  
  > **Note:** You can optimize performance of your multiple-library application by turning off `$shared` for libraries you don't need to open in shared mode.

- Whether the library is an extension library (`$extension`), a library that Omnis opened automatically when you started Omnis and which is in the Omnis Extensions folder or EXTERNAL directory

- Path name of the file (`$pathname`), disk size of file (`$disksize`), and free space in file (`$freesize`)

- Current security level of the library (`$userlevel`)

- Library control procedure (`$controlproc`)

- Whether to ignore external mode (`$ignoreExternal`); setting this to `kTrue` lets you access any format in an external library regardless of the setting of its external attribute

- Groups of library variables (`$libvars` and `$libvardefs`), file formats (`$files`), windows (`$windows`), reports (`$reports`), menus (`$menus`), searches (`$searches`), and all objects the library owns (`$formats`)

- Group of library preferences (`$prefs`, see Library Preferences object below)

### Library Property Reference

| Property | Description |
|----------|-------------|
| `$controlproc` | Library control procedure |
| `$disksize` | Disk size of file |
| `$extension` | Extension library flag |
| `$files` | File formats group |
| `$formats` | All library objects |
| `$freesize` | Free space in file |
| `$ignoreexternal` | Ignore external mode flag |
| `$libvardefs` | Library variable definitions |
| `$libvars` | Library variables |
| `$locked` | Library locked flag |
| `$menus` | Menus group |
| `$pathname` | File path name |
| `$prefs` | Library preferences |
| `$reports` | Reports group |
| `$searches` | Searches group |
| `$shared` | Shared mode flag |
| `$userlevel` | Security level |
| `$windows` | Windows group |

## Library Preferences Object

Library preferences are the set of preferences that apply to each library separately.

### File Options

The first set of attributes refers to options you can set with the **File >> Omnis Preferences >> Options** menu item:

- Whether to export strings in quotes (`$exportedquotes`)
- Whether to store pictures in shared picture format (`$sharedpictures`)
- Whether field names must be unique (`$uniquefieldnames`)
- Whether field names are mixed or upper case (`$mixedfieldnames`)
- Whether field or file format names are case sensitive (`$sensitivefieldnames`, `$sensitivefilenames`)

### Library Tables

There are several attributes containing the various tables each library maintains for things such as fonts and colors:

- The window font table (`$windowfonts`)
- The report font table (`$reportfonts`)
- The color table (`$colors`) and color map (`$colormap`)
- The date format table (`$dateformats`)
- The number formats table (`$numberformats`)
- The Boolean formats table (`$booleanformats`)
- The text formats table (`$textformats`)
- The input masks table (`$inputmasks`)

### Event Recognition Options

There are several option settings controlling object behavior in the library that you can set only through the notation:

- Whether to recognize `#KEYPRESS`, `#KEY`, and `#SKEY` events in procedures (`$keyevents`)
- Whether to recognize `#MOUSEENTER`, `#MOUSELEAVE`, `#MOUSEUP`, `#MOUSEDOWN`, and `#HOLD` events in procedures (`$mouseevents`)
- Whether to recognize `#SHOW`, `#HIDDEN`, `#ENABLED`, and `#DISABLED` events in procedures (`$statusevents`)

### Appearance Attributes

The second set lets you set specific appearance attributes for different user interface elements throughout the library:

- Radio button icon size in pixels (one side of the square) (`$radiobuttonsize`)
  
  > **Note:** This attribute does not apply to three-dimensional radio buttons.

- Check box icon size in pixels (one side of the square) (`$checkboxsize`)
  
  > **Note:** This attribute does not apply to three-dimensional check boxes.

- Lookup value into the current color palette (`$colorlookup`)

- Windows scaling (`$screencoordinates`, `$hscale`, `$vscale`, and `$fontscale`)
  
  > **Note:** This group of attributes handles scaling for different monitor sizes. If `$screencoordinates` is true, Omnis scales the windows in the library to the monitor size in `$hscale` and `$vscale`, the horizontal and vertical size of the monitor in pixels (640x480, for example). `$fontscale` is true if you want to scale fonts as well. You set these through the user interface with the two check boxes **Use screen coordinates** and **Scale fonts**, which you set through the **File >> Omnis Preferences >> Options** menu item.

### UI Element Behavior

The last set lets you control the behavior of certain UI elements:

- Automatic updating of the window while scrolling (Windows only) (`$autoscroll`)
- Disabled buttons still visible when do not gray attribute set (`$visondonotgray`)
- Whether combo boxes have version 2 behavior or version 3 behavior (`$v2combos`, see the section on Lists in Building Windows)
- Whether buttons get the focus on an open, user-defined window (`$canfocusbuttons`)
- Whether to strip trailing spaces from SQL character data (`$sqlstripspaces`)

### Library Preferences Property Reference

| Property | Description |
|----------|-------------|
| `$autoscroll` | Automatic window scrolling update |
| `$booleanformats` | Boolean formats table |
| `$canfocusbuttons` | Buttons can get focus flag |
| `$checkboxsize` | Check box icon size |
| `$colormap` | Color map table |
| `$colors` | Color table |
| `$colorlookup` | Color palette lookup value |
| `$dateformats` | Date format table |
| `$exportedquotes` | Export strings in quotes flag |
| `$fontscale` | Font scaling flag |
| `$hscale` | Horizontal scale value |
| `$inputmasks` | Input masks table |
| `$keyevents` | Key events recognition flag |
| `$mixedfieldnames` | Mixed case field names flag |
| `$mouseevents` | Mouse events recognition flag |
| `$numberformats` | Number formats table |
| `$radiobuttonsize` | Radio button icon size |
| `$reportfonts` | Report font table |
| `$rmouseevents` | Right mouse events flag |
| `$screencoordinates` | Screen coordinates scaling flag |
| `$sensitivefieldnames` | Case sensitive field names flag |
| `$sensitivefilenames` | Case sensitive file names flag |
| `$sharedpictures` | Shared picture format flag |
| `$sqlstripspaces` | Strip SQL trailing spaces flag |
| `$statusevents` | Status events recognition flag |
| `$textformats` | Text formats table |
| `$uniquefieldnames` | Unique field names flag |
| `$v2combos` | Version 2 combo box behavior flag |
| `$visondonotgray` | Disabled buttons visible flag |
| `$vscale` | Vertical scale value |
| `$windowfonts` | Window font table |