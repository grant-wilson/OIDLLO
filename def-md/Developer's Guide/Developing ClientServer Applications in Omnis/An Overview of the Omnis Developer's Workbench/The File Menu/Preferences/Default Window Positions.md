Default Window Positions

Choosing this menu item lets you modify the initial positions for various Omnis windows, which is
particularly useful for developers with large monitors or more than one monitor.  When you choose this
item, Omnis opens several empty windows and installs a Window Positions menu in the menu bar.

The lower part of the Window Positions menu is a list of all the window classes and selecting one of these
items brings the appropriate window class to the top.  You can then move and, if appropriate, resize it to
represent the initial opening position for the windows in that class.  To move a window, drag the window
title bar with the mouse and move it to the required new position.  To resize a window, click on the size box
at the bottom right-hand corner (Macintosh) or the window border (Windows) and drag it to the required
size.

The Close item on the Window positions menu closes all the windows and saves the positions in the library
file as a table called #WIWINDPOS (Windows) or #WINDPOS (Macintosh).  You can copy this from
library to library using the Utilities menu or a dot notation expression.  Standard positions resets all the
window positions and sizes to the default Omnis positions, which depend on the size of the primary
monitor.   Revert to saved resets all the positions and sizes to the last Save.

The next item on the menu is a hierarchical menu which changes depending on which window is on top.
This has an Undo item for the top window, a Standard position item for the top window, and a Stack
windows toggle.  Stack Windows is only available for windows which stack and not for tools windows and
so on.  If you set the Stack Windows option for a class, the window size is the maximum dimensions of the
stack of windows, not a single window.  If more than one class intersects on screen, windows from both
classes tend to form a single stack.

