# Popup menu

Installs a specified menu as a popup menu at a designated screen location, allowing users to select from menu options at runtime.

**Platform:** All

**Parameters:**
- Menu name
- x coordinate, y coordinate (optional)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Popup menu menu-name (x-coordinate,y-coordinate)
```

This command installs the specified menu as a popup menu at the specified location. The location is the x,y screen coordinate relative to the (0,0) position. In Windows, the coordinate (0,0) is the point directly under the menu bar within the Omnis application window. On macOS, (0,0) is literally the top left corner of the screen. If you omit the x,y coordinates, the menu pops up at the current mouse position.

> **Note:** The `mouseover()` function returns the mouse position relative to the open window and not the Omnis application window. Using this function to specify the x and y position of the popup menu may not produce the effect you want.

`Popup menu` behaves much like `Popup menu from list` except the source of the popup is a user-defined menu. It clears the flag if the user does not select a menu line; otherwise, the line selected from the popup is executed.

**Examples:**

```omnis
; window control procedure
If #CLICK & #OPTION
  Popup menu MYMENU
  ; pops up where the user Option-clicks
End If
```

**See also:** Popup menu from list