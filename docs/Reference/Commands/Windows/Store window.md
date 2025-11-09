# Store window

Stores changes made to an open window into a specified window format in memory.

**Platform:** All

**Parameters:**
- `open-window-name` - The name of the currently open window
- `window-format-name` - The name of the target window format

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Store window {open-window-name/window-format-name}
```

## Description

This command stores changes to an open window into a specified window format. The format is stored in memory only. It converts the attributes and objects for an open window into an existing window format, copying and converting the specified open window into the data for the specified window format. This is particularly useful when changes have been made using notation.

### Saving the format

Changes made to an open window and subsequently stored in a window format are lost when the library file is closed. In other words, this command stores the window format in memory only. To save the format to disk, a separate command (`Save format`) must be issued. The two separate stagesâ€”storing changes in memory and saving changes to diskâ€”allow more flexibility and choice in developing your library.

The `Store window` command is not reversible, and the flag is set if the window is successfully converted. Runtime errors occur if the specified window or format cannot be found or if the specified format is not a window format.

## Examples

```omnis
Open window W1
Calculate $topwind.$objs.Field1.$forecolor as 3
Store window {W1/W2}
Save format {W2}
; Note: W2 must exist at runtime
```

## See also

- `Save format`