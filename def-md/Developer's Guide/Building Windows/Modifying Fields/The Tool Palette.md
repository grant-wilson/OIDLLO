Modifying Fields

Having built a window prototype, you
can now modify it by changing or
adding fields.  You can have up to 500
fields on a window and an additional
1,500 background objects.

Arrow tool

Graphic tools

The Tool Palette

Field tools

Text tool

The tool palette is a palette window
that provides you with the tools you
need to modify the objects in a
window.  The palette consists of a set
of tool buttons that let you manipulate
fields, text, background objects, colors,
line styles, and fill patterns.

Color selection

Cursor position
and object size

q Arrow Tool

lets you select, move, and size any object in the window

q Text Tool

lets you insert and manipulate text fields

q Graphics Tools

let you insert and manipulate background rectangles, rounded rectangles, ovals, and
lines

q Field Tools

let you insert and manipulate several kinds of fields (see below)

q Color Tools

let you set the fill pattern, foreground color, and background color of a selected object

q Line Tools

let you set the line size and line color of a selected graphic object

q Text Color Tool

lets you set the color of a selected text field

The bottom of the tool palette displays, as you hold down the mouse button,  the current
screen pixel coordinates of the drawing cursor (horizontal and vertical) and the size of
the object you are drawing in pixels.

The Text, Graphics, and Field Tools all let you draw one or several objects at a time.  To draw a single
object,
•  Click on the tool button

After you finish drawing the object, the tool palette deselects the tool you picked.  To draw several objects of
the same type without having to click on the palette each time,
•  Double-click on the tool button

This approach leaves the button selected until you select another button, letting you draw several objects of
the same type.

(cid:112)(cid:32) Double-clicking on an empty area of the design window will draw a field of the same kind

as the last field you drew.

After choosing the button, to draw the object,
•  Click and drag the mouse on the window to define the area where you want the object to be

When you release the mouse, Omnis draws the object inside the bounding rectangle you've specified.  You
can then use the Color and Line Tools to experiment with the style of the object you've drawn.

The various color tools each bring up a color palette that lets you specify the
color you want to use.  An Omnis color palette consists of a sixteen-by-
sixteen box square of colors (256 colors) and a top line representing the
sixteen standard colors.  You can choose a standard color or any of the 256
custom colors for any object.

The box in the first row marked with an X stands for the default color, the
color you set through the operating system as a standard background or
foreground color.  When you first see the tool palette, the color tools all
appear as boxes with an X because they are all set to the default color.

(cid:112)(cid:32) You will usually want to use the default colors for

pushbuttons or other fields that Omnis can grey, as the results may be unpredictable in
terms of color mixtures if you are not using the standard colors.  If you use color

extensively, you should experiment thoroughly with all the combinations of possibilities
for visibility, graying, and transparency to make sure you are getting the effect you want
under all circumstances.

Since you can have overlapping windows in design mode, you can cover up the tool palette while working
on a window.   You can bring the palette to the top by clicking on its top bar or by choosing the Tools To
Top item on the Modify menu.

You set the font, size, style, and justification of text through the Text menu, which has the
following menu items:

q Font

lets you select from the fonts you've placed in the font table (see the discussion of the
File>>Preferences>>Change Font Tables menu item in Preferences)

q Size

lets you select a typeface size

q Style

lets you make the text plain, bold, italic, or underline

q Left, Right, and Center

let you set the justification of the text

(cid:112)(cid:32) If you include a square bracket notation expression in the text, Omnis will evaluate the

expression when the user opens the window.

Double-clicking on a text field gives you a text cursor and lets you edit the text.  You can select individual
characters and change their style through the Text menu choices above. The font and size of individual
characters cannot be changed.

(cid:112)(cid:32) The Edit>>Paste From File menu item lets you import a text file directly onto a window.

Omnis displays the field attributes tool box automatically for a new field.  If you want to see it at a later
time, double-click on the field.  If the box is behind another window, you can bring it forward with
F6/Cmnd-6.
(cid:73)(cid:32) Often when you place fields on a window, you will find it useful to be able to move the
field attributes tool box elsewhere on the window.  You can set up the initial position of
the field attributes tool box using the Default Window Positions option on the
Preferences menu (File>>Omnis Preferences>>Default Window Positions).  You can
move the field attributes tool box by dragging its title bar.

(cid:73)(cid:32) If you define an area that is one line deep and smaller than the maximum length of the

field as defined in the file format, then Omnis sizes the field to its maximum length.
However, character fields longer than 40 characters truncate to a length of 40.

(cid:73)(cid:32) Pushbuttons, lists, single-line entry fields, and display fields normally have a height based
on their font size. Other fields such as pictures and button areas use pixel coordinates that
define the top-left and bottom-right corners.  This default scheme ensures that if you move
the window to an alternative platform with different fonts, you do not get buttons with the
text cut in half horizontally. The disadvantage is that, if the new fonts are bigger, your
objects may now overlap the ones below them on the window.

There is an option in the Arrange menu called Use default sizes that toggles between two options.  When
you deselect this toggle, Omnis stores and displays any fields you place on the window using the top-left and
bottom-right coordinates, and you can size the field to any height.  To return a field to the default, with its
height dependent on the font, select it and choose the Resize to default size menu item from the Arrange
menu.
(cid:73)(cid:32) Use default sizes is a toggle switch, not a setting.  Once you have reset the field to its

default size, you can continue to change its size in the future.

