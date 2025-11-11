(cid:73)(cid:32) Three-dimensional pushbuttons are drawn using foreground color only; Omnis ignores any
background color or fill.  Also, these pushbuttons cannot have multiple lines of text using
the slash method above.

Lists and Tables
List fields, including the standard, table, popup, dropdown, and combo box lists, present lists of data to the
user for data entry, data display, or field value choice.

List

Table

Popup list

All of these fields depend on underlying
Omnis list variables; see Lists for more
detail on lists and list programming.  All
lists have a vertical scroll bar to scroll the
values up and down.

Combo box

Dropdown list

You can select any number of lines in a
list if you have the Show selected lines
attribute checked, and the selection need
not be contiguous.  To select a range of
lines, the user clicks on a line and drag the
mouse up or down, then releases it when
he or she reaches the end of the desired selection.  The user can use a shift-click (contiguous selection) or
Ctrl/Cmnd-click (non-contiguous selection) to select multiple lines.  The user can also use Ctrl/Cmnd-click
to deselect individual lines in a list.  To deselect all the selected lines in a list, the user clicks on the white
space at the bottom of the list.

You can also select lines programmatically, and the list variable has ways to identify selected lines.

(cid:112)(cid:32) See the above tip on local entry fields for a way to enter data into lists.  Table fields

provide a more friendly interface for many purposes, since you can directly enter data into
them; see below.

Enter calculation for list

List fields again have Object Name  and Data Field Name fields to link the field to a variable.  In this
case, the Data Field Name must be a list variable.

In addition to the Tab Order, Invisible, Active, and Enabled attributes as above, list fields have the
following attributes:

q Show selected lines (list, table, popup list only)

allows selection of multiple lines

q Horizontal scroll bar (list, table only)

displays a horizontal scroll bar to let the user scroll the list to view multiple columns.

