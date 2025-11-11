Entry and Display Field Calculations

You can specify a validation expression for the data in the field.  You can use input masks to force the user
to put in data in certain basic formats, but more complex logical constraints require an expression.  Using
the or Check Calculation field, you can enter an Omnis expression.  When the user leaves the field, Omnis
validates the data by calculating the expression. If the expression evaluates to false, Omnis beeps and
returns the cursor to the field.

For display fields, the Calculation field lets you compute the value to display with an Omnis expression.

Scrolling

Entry and display fields permit scrolling with scroll bars; entry fields allow it without scroll bars as you type
into the field.  For single-line fields, data scrolls horizontally as you type past the edge of the field or use the
arrow keys to move beyond the edge.  No scroll bars appear on single-line fields regardless of the scroll bar
attribute settings.  For multiple-line fields, data wraps around instead of scrolling horizontally unless you
specify a Horizontal scroll bar.  It also scrolls vertically as you type past the right edge on the last line of the
field.  If you specify a Vertical scroll bar, you give the user complete control over field movement.

(cid:112)(cid:32) Experiment with these settings to see what works best in different circumstances.  In many

cases you won't need actual scroll bars on multiple-line entry fields.  You will always
require scroll bars on multiple-line display fields if the field size from the file format field
exceeds the size of the field on the window.

