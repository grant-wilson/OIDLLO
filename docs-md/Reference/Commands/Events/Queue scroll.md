Queue scroll

Platform:
Parameters:

All

Flag affected:

NO

Reversible:
¤ Page
Scroll direction, that is, Left|Right|Up|Down
Field name or field number
(Units)

NO

Syntax:

Queue scroll

(scroll-direction[,Page]) {field-name|number [(units)]}

This command queues a "scroll" event in a scrollable field. It simulates a mouse click or page key on a
scrollable field. A field can be scrolled up or down, left or right provided that the appropriate scroll bar is
available. This event cannot be used to scroll a window.

The Units parameter specifies the number of lines to scroll up or down in a vertical scroll bar for a field;
one unit represents one line. For a horizontal bar, the unit is approximately one character.

If the Page option is selected, the event simulates clicking above or below the "thumb" and is the same as
using the Page up or Page down key.
; initializing proc for window to display end of text field
Queue scroll (Down, Page) {FIELD1}
Set window control procedure Win/100 {Control}
Queue scroll {#L1 (5)}
; scrolls the field list by 5 lines

