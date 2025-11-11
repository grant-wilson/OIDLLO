This dialog has a section for describing the style of the window frame and control options, a place to enter
the window title, and a set of behavioral toggle check boxes.

Window Style
There are five types of frame and five window features out of which you can construct your window.  The
frame types include several variations on the standard and palette window types discussed at the beginning
of the chapter.

Window style

Title

Description
standard window,
title, thick border

Example

Window style

Dialog

Description
standard window,
title, thick border

Example

Simple

standard window, no
title, regular border

Window style

Palette

Description
palette window, title

Example

No frame

standard window, no
title, no border

If you choose a title or palette window, you can enter the title in the field at the bottom of the dialog.  You
can include square bracket notation in the title; Omnis evaluates the expression when a user or procedure
opens the window, so you have dynamic control over the contents of the window title.

The control options include several different kinds of window controls:

Close box

Title bar

Maximize or
Zoom box

Minimize box

Horizontal scroll bar

Grow or Size box

q Close box

lets you close the window; includes the Control menu on Windows

q Grow or size box

lets you change the size of the rectangular window

q Maximize or zoom box

lets you expand the window to full screen or contract it to normal size

q Minimize box

lets you minimize the window to an icon

(cid:73)(cid:32) The minimize box is a standard Windows feature.  On the Macintosh, when you click on
the minimize box, Omnis transforms the window into an icon on the Desktop with a label
under it that displays the title of the window.  You can use a dot notation expression to
shorten the title if you need to.  Omnis hides this icon on the Macintosh when you suspend
Omnis so as not to confuse other users.  You can also test a window for being minimized
with a dot notation expression using $minimizebox (see the section on dot notation in
Omnis Programming—Data Structures for details).

q Scroll bars

horizontal and vertical scrolling control

The following table shows the control options you can add to the frame for the different kinds of window
frames on the several platforms

Frame Type
Title

Dialog

Simple
Palette
No frame

Windows 3.1 Attributes
close box (with Control menu),
size box, maximize box, minimize
box, horizontal scroll bar, vertical
scroll bar, title
title, close box

Macintosh Attributes
close box, grow box, zoom box, minimize
box, horizontal scroll bar, vertical scroll bar,
title

title, close box (close box has no effect on the
Macintosh)

close box, title

close box, title

