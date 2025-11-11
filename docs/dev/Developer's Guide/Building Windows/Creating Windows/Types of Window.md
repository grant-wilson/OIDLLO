# Window Types and Appearance

Omnis window appearance depends on the platform. A window frame is the collection of attributes that surround the window rectangle on the screen. 

Graphically combining the columns from the database is described in the Window Prototyper section below.

## Types of Windows

There are two types of Omnis windows: **standard** and **palette**. You can create a third type, **modal**, from the standard type.

### Standard Windows

You can overlap standard windows by bringing one in front of another through a click on a window other than the top window.

### Palette Windows

A palette window is always on top of standard windows. You use a palette window to present a selection of pushbuttons (with icons) for controls common to more than one window (an example is the Omnis tool palette). Palette windows have a narrow title bar and an optional, small close box.

### Modal Windows

A modal window is a window that forces the user to close the window before taking any action not a part of that window. 

You can give a standard window the attribute `Bring in front of Palettes`, which will open the window on top of any open palette windows, and disable the `Allow clicks behind` and `Enable menu bar` attributes to disallow any other application actions. This creates a modal window. You set all these options through the Window attributes dialog; see the section below describing that dialog for details.

> **ℹ Note:** User-defined windows always display in front of Omnis-defined windows. One consequence of this is that if you create popup menus that display Omnis-defined windows, you will not see them if you have a user-defined window open.