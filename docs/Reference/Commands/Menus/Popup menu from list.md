# Popup menu from list

This command installs the specified list as a popup menu at the specified location on screen.

**Platform:** All

**Parameters:**
- List name
- x coordinate, y coordinate (optional)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Popup menu from list list-name (x-coordinate,y-coordinate)
```

## Description

This command installs the specified list as a popup menu at the specified location. The location is the x,y screen coordinate relative to the 0,0 position. In Windows, the coordinate 0,0 is the point directly under the menu bar within the Omnis application area. On macOS, 0,0 is literally the top left corner of the screen.

`Popup menu from list` behaves much like the `Popup menu` command except the source of the menu is a list. The specified list can contain any number of rows but only the first column and a limited number of rows are displayed in the popup menu.

If you omit the x,y coordinate from this command, the menu pops up at the current mouse position.

> **Note:** The `mouseover()` function returns the mouse position relative to the open window and not the Omnis application window. Using this function to specify the x and y position of the popup menu may not produce the effect you want.

This command clears the flag if the user does not select a list line and `#L` is unaffected. After the command has executed, the function `lst()` can be used to return the line selected.

## Examples

```omnis
; window control procedure
If #HOLD & #OPTION
   Popup menu from list MYLIST
   ; pops up at the current mouse position by default
   Switch on lst(MYLIST,0,#L)
      Case 1
         ; do something
      Case 2
         ; do something else
   End switch
End If
```

## See also

- `Popup menu` command
- `lst()` function