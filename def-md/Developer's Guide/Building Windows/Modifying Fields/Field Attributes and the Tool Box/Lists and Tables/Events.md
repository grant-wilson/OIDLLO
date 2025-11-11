You can enter additional search elements as you go; Omnis automatically narrows the search.  You can use
the + and - keys to search for the next or previous line in the list that matches the string.

The List Search Calculation field in the table tool box for tables that are not enterable lets you enter the
name of a column in the list that defines the table.  Omnis will then search the list as above using the
specified column.

Events

The various list fields generate the following kinds of events for procedures:

q #CLICK

when the user changes the selected line with either a mouse click or the keyboard; clicking on the
currently selected lines does not generate a #CLICK if the list field does not have Show selected lines
turned on.

q #DCLICK

when the user double-clicks on the selected line or presses Return

q #TAB, #BEFORE

when the user tabs into a list field

q #TAB, #AFTER

when the user tabs out of a list field

q #MOUSEENTER

when the mouse passes into the list field

q #MOUSELEAVE

when the mouse leaves the list field

q #KEYPRESS

when the user presses a key while in the list field

The events for a table field operate on two levels.  You define a procedure for the table field that gets all the
events for the table, and the procedures for the fields inside the table get events associated with each field.
There is a special event associated with the table:

q #INSIDE

TRUE when the cursor is within the table

As the cursor enters the table, Omnis calls the table procedure, #BEFORE is true, and #INSIDE is false.  As
the cursor enters the first field, Omnis calls the field procedure, #BEFORE is true, and #INSIDE is true.
Once the cursor enters the fields in the table, each event triggers the field procedure followed by the table
procedure with the above events.  As the user leaves the last field, Omnis first calls the field procedure with
#AFTER and #INSIDE true, followed by the table procedure with #INSIDE is false.

The normal event processing loop therefore gains an extra layer, with the table field supplying an extra
layer of control procedure.

(cid:112)(cid:32) You can call the Quit to enter data command at any level in this event hierarchy to

prevent Omnis from calling the other levels.  There is a performance benefit in including
Quit to enter data at the field level,  as in the following code fragment:

If #BEFORE & not(#CANCEL)

; Process the event

Quit to enter data

End If

You can also use the #LCHANGED variable for lists to detect changes to fields under different conditions,
as in the following code fragment for a table procedure:

; Table field procedure

; #INSIDE is true for events of fields inside the table
If #INSIDE

If #AFTER & #LCHANGED

; we are about to leave the current field
; and the line has been changed,
; do something

End If
If #BEFORE & #LCHANGED

; we are entering the new current field
; and the line has been changed,
; do something

End If
If #CLICK & #LCHANGED

; a field in a different line has been clicked
; on and the line has been changed,
; do something

