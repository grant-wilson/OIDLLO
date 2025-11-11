q Icon ID

the picture data file ID
corresponding to the icon in
use

q Use 3D border

use a 3D border around the
icon

q Text only

displays only the text of the
field, not the icon
(cid:73)(cid:32) Button areas do

not have 3D
effects, since
they are
invisible.

Formatting Attributes and
Input Masks

These attributes specify constraints on the display and input of data through entry fields and combo boxes.
The tool box screen for each is similar.  Combo boxes don’t have formatting attributes, just input masks.

The format string or input mask is a line of text in a special syntax that you enter into a combo box.  You
can pull down a set of predefined formats from the system tables (see File>>Omnis Preferences for dialogs
letting you edit these predefined formats).  You can also create the line through a series of buttons that add
an element to the text.  The specific buttons depend on the format type setting in the dropdown list on the
right (see screen shot above).  See the individual data types in Omnis Programming—Data Structures for
details.

(cid:112)(cid:32) You can also edit the text line directly using the special characters, if that's faster for you.
Experiment with the buttons to see what the special characters are and how they affect the
formatting or input of text.  See the section on Format Strings in Omnis Programming—
Data Structures for full details.

There are several pushbuttons in the tool box for formatting attributes and input masks.  Most, as noted
above, let you build the format string with specific components.  There is one additional pushbutton that
appears if you edit a standard, drop down format from a system table:

q Replace Definition

replaces the format string you selected with the updated version in the appropriate system table

(cid:83)(cid:32) If you replace the system table format, any field that uses that format will change its

formatting based on the updated format string.  You can make your new format available
to all the other windows in your library, but you can also change all those windows based
on the new format, a double-edged sword.  Be sure, if you replace the system table
definition, that you really want to change all the fields that use that definition in your
library.

