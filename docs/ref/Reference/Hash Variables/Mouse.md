# Mouse Events

Omnis can detect and report events to your procedures each time the mouse button is clicked or the mouse pointer passes over the boundary of a field (not to be confused with the cursor tabbing into a field). `#HOLD` and `#RHOLD` are reported only for draggable fields. The remaining variables are reported only when the `$mouseevents` and `$rmouseevents` library preferences are enabled.

## Event Variables

### #HOLD

True when the mouse button is held down beyond the double-click threshold time; reported only for draggable fields. Under Windows, the right button equivalent for this message is `#RHOLD`.

### #MOUSEDOWN

True when the mouse button is first clicked on a non-text field. It is reported only when `lib.$prefs.$mouseevents` is true. Under Windows, the right button equivalent for this message is `#RMOUSEDOWN`.

### #MOUSEENTER

True when mouse pointer passes over the boundary while entering a field or window; not to be confused with a field "getting the focus".

Omnis can detect and report events to your procedures each time the mouse cursor enters or leaves the boundary of a field. For better performance, mouse events are not normally generated; they are reported only when `lib.$prefs.$mouseevents` is true.

### #MOUSELEAVE

True when mouse pointer passes over the boundary while leaving a field or window; not to be confused with a field "losing the focus".

Omnis can detect and report events to your procedures each time the mouse cursor enters or leaves the boundary of a field. For better performance, mouse events are not normally generated; they are reported only when `lib.$prefs.$mouseevents` is true.

### #MOUSEUP

True when the mouse button is released on a non-text field. Note that a field that has received a `#MOUSEDOWN` event does not necessarily get the ensuing mouse up event because the mouse can be dragged off the field. It is reported only when `lib.$prefs.$mouseevents` is true. Under Windows, the right button equivalent for this message is `#RMOUSEUP`.

### #RHOLD

Under Windows, this message variable is true when the right mouse button is held down beyond the double-click threshold time. On the Macintosh, this event is reported when an Option-click is generated. It is reported only for draggable fields.

### #RMOUSEDOWN

Under Windows, this message variable is true when a field is clicked on using the right mouse button. On the Macintosh, this event is reported when the user Option-clicks on a field. It is reported only when `lib.$prefs.$rmouseevents` is true.

### #RMOUSEUP

Under Windows, this message variable is true when the right mouse button is released over a field. On the Macintosh, this event is reported when the user releases the mouse having Option-clicked on a field. It is reported only when `lib.$prefs.$rmouseevents` is true.