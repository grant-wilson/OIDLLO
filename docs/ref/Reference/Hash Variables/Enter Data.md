# Enter Data

Omnis is continually processing events, both in and out of Enter data mode. Each time the user clicks on a window, field, close box, and so on, the event sets up values of `#EF`, `#EN`, `#ER`, `#MFIELD` and `#EM` to describe the user's action and the response which Omnis will make to it. The field and control procedures defined in the library are called as part of the event processing loop and, within these procedures, you can change the values of `#ER` before Omnis takes action.

The enter data variables `#EM` and `#ER` have equivalent message variables and commands. For example, `If #ER=7` could be replaced by `If #CANCEL`, and `Calculate #ER as 4` could be replaced by `SNA perform a tab`. `#EM` and `#ER` are retained in this version for compatibility with earlier versions of Omnis.

## #EDATA

True when Omnis is in enter data mode. By testing its value with an `If #EDATA` command, a procedure can be made to act differently when in or out of enter data mode.

## #EF

Read-only numeric variable which stores the number of the field in which data is being entered.

## #EFLD

Read-only variable which stores the identity of the current field; the variable whose name is `#EN`. It is equivalent to `Fld(#EN)` but is more efficient.

It can be used to change the contents of the current field but not the identity of the current field. For example, `Calculate #EFLD as #D` changes the contents of the current field to the current date but does not make `#D` the current field on the window.

```omnis
Set current list #EFLD
; this can be used in a field procedure for a list
; to set the current list to that list.
If #AFTER & (dat(#EFLD) = #D)
    OK message {User has entered today's date}
End If
```

## #EM

Read-only numeric variable which stores a number corresponding to the mode or current status of the enter data command. The numeric values stored are in the range 1 to 12. You can get some of this information from notation attributes as well and some values are duplicated as hash variables.

### #EM=1
The user is about to enter data in the field with field number `#EF` and name `#EN` for the first time. A control procedure could test for this value, for example, in order to calculate an initial value for the current field. It is equivalent to `#BEFORE1`.

### #EM=2
The user is about to enter data in the field with field number `#EF` and name `#EN`, but not for the first time. It is the same as `#BEFORE2`.

### #EM=3
The user has just entered data in the field with field number `#EF` and name `#EN` and any check calculation or unique index tests have been made. For a group of radio button fields, `#EM` is equal to 3 when the user leaves the group; movement within the group is reported with `#EM=4`.

A control procedure could test for `#EM=3`, for example, to check the validity of the entered field value. It is equivalent to `#AFTER`.

### #EM=4
The user has clicked on the field with field number `#EF` and name `#EN`. This is not reported for entry fields. For list fields, `#EM=4` denotes that the selected line of the list has been changed by the user. A `#EM=3` for the previous field is sent before the `#EM=4` message. `#EM` is also set equal to 4 whenever the end-user moves from one radio button to another within a radio button group.

### #EM=5
The user has double-clicked on the list field or picture field with field number `#EF` and name `#EN`. Pressing Return when in a list field is equivalent to double-clicking; in this case, `#EM=5` and `#ER=6` provided that the Return key has not been disabled. Pressing Shift-Return in a list field is the same as pressing the Return key elsewhere and does not set `#EM=5`.

### #EM=6
The user has clicked on the disabled or display field with field number `#EF` and name `#EN`.

### #EM=7
The user has double-clicked on the disabled or display field with field number `#EF` and name `#EN`.

### #EM=8
This value is used to report incoming data from a DDE channel. On the Macintosh, `#EM=8` indicates a subscriber field update (System 7 feature). It is equivalent to `#SENT`.

### #EM=10
The user has clicked on another window. `#EN` contains the name of the window and `#EF=0`.

### #EM=11
A window has been brought to the fore for the first time, i.e. `#TOTOP1`.

### #EM=12
A window has been brought to the fore for the second or subsequent time, i.e. `#TOTOP2`.

## #EN

Read-only string variable which stores the name of the current data entry field during data entry; empty when a pushbutton is selected.

## #ER

Numeric variable which stores the result of the last enter data activity as a number, for example, pressing Tab would set `#ER` to 4. `#ER` can be changed in a control procedure to change the normal operation of enter data. The Set next action commands provide a convenient method of altering `#ER`. `#ER` can have a number of values conveying useful information:

### #ER=0
Chooses the first appropriate field for data entry on the window and sets the values of `#EF` and `#EN` accordingly. Sets `#ER` and `#EM` equal to 1.

Omnis 7 maintains internal flags to record whether data is being entered in a particular field for the first time or a subsequent time. `#ER=0` clears all these internal flags. (These internal flags are different from 'the Flag' used in the command description.)

### #ER=1
Omnis displays the cursor at the field with field number `#EF` and name `#EN` and waits for the user to enter a field value. Once the user has entered a value and taken some action to leave the field, then the value of `#EM` is set equal to 3 and the value of `#ER` is set according to the action of the user:

- **Tab pressed:** `#ER = 4`
- **Shift-Tab pressed:** `#ER = 5`
- **Ok clicked or Return pressed:** `#ER = 6`
- **Cancel clicked or Esc pressed:** `#ER = 7`
- **Another entry field clicked:** `#ER = 2000+n`
- **Display or disabled field clicked:** `#ER = 3000+n`
- **Display or disabled field double-clicked:** `#ER = 4000+n`

where n is the number of the field which is clicked or double-clicked on.

### #ER=2
Omnis sounds the bell and proceeds as for `#ER=1`.

### #ER=3
Omnis clicks on the field with field number `#EF` and name `#EN` and waits for the user to enter a field value. Subsequent action is the same as for `#ER=1`. If the field is a pushbutton or list field, then `#ER=3` sets `#EM` equal to 4.

### #ER=4
Omnis removes the cursor from the current field, chooses the next field for data entry in field number order and sets the new values of `#EF` and `#EN`. Sets `#ER` equal to 1 and `#EM` equal to 1 (or 2 if data is to be prompted for a second or subsequent time).

### #ER=5
Omnis removes the cursor from the current field and chooses the next field for data entry in reverse field number order and sets the new values of `#EF` and `#EN`. Sets `#ER` equal to 1 and `#EM` equal to 1 (or 2 if data is to be prompted for a second or subsequent time).

### #ER=6
Terminates the enter data command with the flag set.

### #ER=7
Terminates the enter data command with the flag clear.

### #ER=8
Used to indicate data entry via a DDE conversation. Sets `#EM=8` and `#EF`, `#EN` to the field being updated. This is used on the Mac to indicate Subscriber field update. See `#SENT`.

### #ER=10
Omnis closes the top window.

### #ER=1000+n
Sets `#EF` equal to n and `#EN` equal to the field name of field n. Sets `#ER` equal to 1 and `#EM` equal to 1 (or 2 if data is to be prompted for a second or subsequent time).

### #ER=2000+n
Sets `#EF` equal to n and `#EN` equal to the field name of field n. Sets `#ER` equal to 3 and `#EM` equal to 1 (or 2 if data is to be prompted for a second or subsequent time).

### #ER=3000+n
Sets `#EF` equal to n and `#EN` equal to the field name of field n. Sets `#EM` equal to 6. Sets `#ER` equal to 1000 + the number of the current entry field, i.e. the field where data entry was occurring when the click on the display or disabled field was made.

### #ER=4000+n
Sets `#EF` equal to n and `#EN` equal to the field name of field n. Sets `#EM` equal to 7. Sets `#ER` equal to 1000 + the number of the current entry field, i.e. the field where data entry was occurring when the click on the display or disabled field was made.

> **Note:** A double-click on a display or disabled field is reported as a click followed by another click, i.e. `#ER` is set equal to 3000+n and then to 4000+n.

## #MFIELD

Read-only variable which stores the number of the field associated with the current event. This is not necessarily the same as `#EF` because you can trigger events for other fields while the edit cursor remains in the "current" field.