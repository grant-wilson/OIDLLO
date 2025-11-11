(cid:73)(cid:32) The File>>Omnis Preferences menu also lets you see and change the standard strings for
the different types of format strings and input masks.  You can remove a given format by
entering a blank format in place of it; the menu will display the blank.  There is no way to
remove blank lines from this list, because removing them would change the formats
assigned to all the fields that reference them, which isn’t what you want to do.

When Omnis puts data into a field controlled by formatting attributes, it displays the data according to the
format string, regardless of the format in which a user entered the data.  When a user enters data into a field
controlled by an input mask, Omnis rejects any text that does not conform to the format you have specified
as the input mask.

Entry and Display Fields
The entry and display fields are the workhorse fields of Omnis that lets a
user enter and display data.  These fields have an Object Name, which is the
name of the object, and a Data Field Name corresponding to a file format
field or variable.  The data in the field appears in the CRB in the named field
or variable. The main difference between the two types of field is that the
display field is read only whereas you can enter data into the entry fields.
You can programatically change a display field into an entry field with the Enable field command.

These fields have several attributes:

q Invisible

the field is invisible to the user but available to procedures as a data value

q Local

the field recalculates when the previous, non-local field changes (see below for details)

q Active

specifies whether the user can enter the field; if you make the field inactive by unchecking this check
box, the user cannot enter the field, cannot tab to it, or do anything else to it; this lets you completely
disable the field except for mouse-enter and mouse-leave events if you have enabled mouse events

q Enabled (All except entry and display fields)

specifies whether the user can change the data in the field; if you make the field disabled by unchecking
this check box, the user can enter the field, scroll, and so on but cannot change data, data size, or any
other characteristic of the field; also, the field doesn’t accept events aside from certain events based on

the field type such as mouseup and mousedown; you use this to protect the data in the field by making it
read only

q Calculated (Display field only)

computes the field value from the expression in the Calculation field

q Unique index check

applies to indexed fields in an Omnis data file; when you try to leave the field, Omnis checks that the
value does not already exist in another record

q Automatic find

applies to indexed fields in an Omnis data file; when you try to leave the field, Omnis looks for a
matching record from the indexed data file field you specify

q Zero shown empty

in a number field, zero values show as blank

q Upper case only

translates all text to upper case letters

q Negatives allowed

in a number field, you can enter negative values

q Show nulls

display "NULL" if a field value is undefined; if you tab out of the field with a NULL value displayed,
Omnis does not execute the field procedure

