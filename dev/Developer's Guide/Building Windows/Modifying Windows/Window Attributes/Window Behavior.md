# Window Behavior

The six check boxes on the right side of the Window attributes dialog control the behavior of the window. Most have to do either with modal window behavior (see the discussion of window types at the beginning of the chapter) or with the style of data entry.

## Distance Measurement

The radio buttons **Inches** and **Cms** let you select inches or centimeters as the distance measurement on rulers or other aspects of the window.

## Click Behavior

The two boxes relating to clicks control how you treat clicks on windows other than the active window. That is, Omnis lets you have more than one open window, but only one is active at any given time. When you click on a window other than the active window, the usual behavior is to make that window active, bringing the window to the front of the other windows.

### Allow clicks behind

Lets the user bring another window to the front of this one.

> **Note:** The **Allow clicks behind** attribute controls the window you are making inactive, not the window you are activating. This is because you want the active window to control the behavior of the mouse, giving you the choice of refusing to allow other windows to come to the front (modal window behavior).

### Keep bringtofront clicks

Usually when you click on a window to make it active, the window system treats the click as a command to bring the window to the front but not to take any further action. This means the user must click again on, say, a pushbutton, to make the window do something.

Activates a control under the mouse when you click on an inactive window.

## Menu and Palette Options

### Enable Menu Bar

Turns on the menu bar.

> **Note:** Disabling the menu bar again lets you control what the user can do, disabling any ability to move to another window or to take any action other than that allowed by the current window (again, modal behavior).

> **Warning:** The default setting enables the menus, and you should disable the menus only with care when designing a new library.

### Bring in front of palettes

Opens the window on top of all windows including palettes (another part of modal behavior).

> **Note:** You need this attribute only if you are using palette windows.