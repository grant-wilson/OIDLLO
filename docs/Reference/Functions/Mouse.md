Mouse

mousedn()
mouseover()
mouseup()
rmousedn()
rmouseup()
When mouse events are enabled using the $MouseEvents library preference item, the mouse functions
return information about the position and button status of the mouse pointer.

For example, the following procedure can be used to create a spin button.
(cid:73)(cid:32) The repeat loop must terminate when the mouse moves off the button area.
If #MOUSEDOWN

Local variable LREF (Item reference)
Set reference LREF to mouseover(kMItemref)
Repeat

; increment field value while mouse is down
Calculate M1 as M1+1 (Redraw field)

Until not(mousedn())|not(mouseover(kMItemref)=LREF)

End If

mousedn()

mouseover()

mousedn()
(Note no argument) Returns true if the mouse button is held down, otherwise returns
false. This function returns a Boolean value describing the state of mouse button (the
left-hand mouse button under Windows).

mouseover(constant)
Returns information about the mouse position defined by a predefined constant at the
instant the function is evaluated. The function only works in an "open" user-defined
window (not reports or searches). Moreover, it returns references only for field objects
and not background objects (text and graphic objects).

The mouse position is returned in a variety of ways depending on the constant used.
The constant argument can be one of the following:

kMItemref

Returns a reference to the object under the mouse. The open
window itself can be returned as item 0 of the window.

kMCharpos

Returns the nth character in an edit field.

kMLine

kMHorz

kMHorz

Returns the line number for a list.

Returns the horizontal position of the mouse relative to the Omnis
application window.

the horizontal position of the mouse relative to the topmost open
user-defined window; if no user-defined window is open, the
relative position to the Omnis application window

mouseup()

rmousedn()

kMVert

the vertical position of the mouse relative to the topmost open
user-defined window; if no user-defined window is open, the
relative position to the Omnis application window

mouseup()
(Note no argument) Returns true if the mouse button is released after having been
pressed, otherwise returns false.

rmousedn()
(Note no argument) Returns true if the right mouse button is held down (under
Windows), or the Option key is held down while the mouse is clicked (on the
Macintosh).

(cid:73)(cid:32) If rmousedn() is true, then mousedn() is also true but not vice versa.

rmouseup()

rmouseup()
(Note no argument) Returns true if, after being pressed, the right mouse button is up
(in Windows) or the mouse is up after it has been pressed with the Option key held
down (on the Macintosh).

