# Fields and Windows

## Overview

The majority of these message variables are used to monitor the actions of the user when entering data into a field on an open user-defined window. For example, the variable `#CLICK` is used to detect whether the user has clicked on a field or changed a selected item in a list using the keyboard. Most are boolean hash variables taking a true or false value depending on the event triggered by the user, or the status of the current data entry field or open window.

## Message Variables

### #AFTER

True if the user is leaving an entry field in enter data mode. The value can be tested by an `If` calculation command, for example:

```omnis
If #AFTER & not(#CANCEL) & not(len(FIELD))
    OK message {You have not entered enough data}
    SNA Remain on current field
    Quit to enter data
End If
```

### #BEFORE

True if the user is about to enter a data entry field at any time, for example, tabbing into a field. Note that `#BEFORE` is always set to true when `#BEFORE1` or `#BEFORE2` is true.

### #BEFORE1

True if the user is about to enter a data entry field, but only for the first time; see `#BEFORE`, `#BEFORE2`.

### #BEFORE2

True if the user is about to enter a data entry field, but not for the first time; see `#BEFORE`, `#BEFORE1`.

### #CLICK

True if the user has clicked on a field or the keyboard has been used to change a selected item in a list. It is also reported for buttons and check boxes if the state of the radio button or check box is changed. It is not reported for entry fields. The default next action is to remain on the current field.

### #CLOSE

True if the user has clicked on the close box of top window (or double-clicked on the Control-menu box in Windows). It is not reported when a command or menu option closes a window. It is reported together with `#AFTER` when there is a current field.

### #DCLICK

True if the user has double-clicked on a field (including list fields), or pressed Return in a list. It is not reported for entry fields and buttons. The default next action is to remain on the current field.

### #DISABLED

True when a field is disabled with a `Disable fields` command, or using the notation. It is reported only when `lib.$prefs.$statusevents` is true. On windows with more than 10 fields, for example, turning on `$statusevents` can cause performance problems.

### #DRAGREF

Stores a reference to the most recently dragged object; accessed when a procedure receives a `#DROP` message. A procedure can be defined for a target field to trap the `#DROP` event and take appropriate action. Once the contents have been dropped on the target, `#DRAGREF` contains the reference to the dragged field and is synonymous with that field.

### #DROP

Sent to a field when a drag-copy cursor is released over it, or window when a drag-copy or drag-move cursor is released over the white space of a window.

```omnis
; The following procedure is 'behind' target field
If #DROP
    Ok message {The data dropped was: [#DRAGREF]}
    ; The name of the field is #DRAGREF.$Name
    ; and its numeric identifier is #DRAGREF.$Ident
End If
```

### #ENABLED

True when a field is enabled with an `Enable fields` command, or using the notation. It is reported only when `lib.$prefs.$statusevents` is true. On windows with more than 10 fields, for example, turning on `$statusevents` can cause performance problems.

### #HIDDEN

True when a field is hidden with a `Hide fields` command, or using the notation. It is reported only when `lib.$prefs.$statusevents` is true. On windows with more than 10 fields, for example, turning on `$statusevents` can cause performance problems.

### #HSCROLLED

True if the contents of a list, scrollable text field, or window is being scrolled horizontally. Once the procedure behind the field or window has received a scroll message, it can deduce how much is beyond the visible boundaries by employing the notation. This will allow you to decide the direction and magnitude of the scrolling. You cannot use an `SNA` command to alter the default action, that is, the field or window will scroll whatever you do in the procedure trapping the event. You can, however, reverse the action by issuing a `Queue scroll` command in the opposite direction together with the required amount of scrolling.

### #MAXIMIZED

True if an open window has been maximized by clicking on the maximize box (or Zoom box on the Macintosh) on the window's title bar.

### #MINIMIZED

True if an open window has been minimized by clicking on the minimize box on the window's title bar. The minimized window is displayed in the Omnis application window as an icon. These icons can be moved by clicking and dragging. They are closed, along with all other windows, using the `Close all windows` command. To restore these windows to their original size you double-click on the icon. See `#RESTORED` and `#MOVE`.

### #MODIFIED

True if the contents of an entry or picture field have been changed by the user. The `#MODIFIED` message is updated when the `#AFTER` event is generated and Omnis compares the field at that instant with the value at the last redraw of that field. Entry and picture fields are always redrawn as the user tabs into the field, and provided you do not force any explicit redraws while the text is being edited, `#MODIFIED` allows your field procedure to perform validation on entry fields. A `Paste` command issued from a procedure also causes `#MODIFIED` to be true.

```omnis
; Field validation procedure for an entry field
If #AFTER & #MODIFIED
    If (FIELD<200) | (FIELD>500)
        Sound bell
        SNA remain on current field
    End If
End If
```

### #MOVE

True if an open window has been moved by clicking and dragging on its title bar. There is no default action in this case. You can detect this event in a field or window control procedure but an `SNA` command cannot be used to prevent the move from happening. Note that minimized windows also report this event.

### #RESIZE

True if a window or window object (a floating field, for example) has been resized. You cannot use an `SNA` command to alter the default action, that is, the window or window object will be resized whatever you do in the procedure trapping the event.

### #RESTORED

True if an open window has been restored to its original size either by clicking on the maximize box (or Zoom box on the Macintosh) of a window that has already been maximized or by double-clicking on the icon of a minimized window. See `#MAXIMIZED` and `#MINIMIZED`.

### #SENT

True if a subscriber field value (MAC) or a DDE field value (Windows) is updated.

### #SHOWN

True when a field is shown with a `Show fields` command, or using the notation. It is reported only when `lib.$prefs.$statusevents` is true. On windows with more than 10 fields, for example, turning on `$statusevents` can cause performance problems.

### #TOP

Read-only variable which stores the name of the top user-defined window; `#TOP` is empty if no user-defined window is open.

### #TOTOP

True when the top window changes, that is, when a new window is brought to the fore either for the first time or for subsequent times. This occurs when another window is closed or a menu option brings the window to the top, for example. The event is sent to the current library control procedure and to the window control procedure of the new top window. In contrast to `#WCLICK` which is generated before the new window comes to the top, the `#TOTOP` message is generated after the new window has surfaced and the `#TOP` variable is equal to the name of the new top window. Note that `#TOTOP` is equivalent to `#TOTOP1` or `#TOTOP2`.

### #TOTOP1

True when a window comes to top for the first time. When this event is sent its behavior is the same as for `#TOTOP`.

### #TOTOP2

True when a window comes to top but not for the first time. When this event is sent its behavior is the same as for `#TOTOP`.

### #VSCROLLED

True if the contents of a list, scrollable text field, or window is being scrolled vertically. Once the procedure behind the field or window has received a scroll message, it can deduce how much is beyond the visible boundaries by employing the notation. This will allow you to decide the direction and magnitude of the scrolling. You cannot use an `SNA` command to alter the default action, that is, the field or window will scroll whatever you do in the procedure trapping the event. You can, however, reverse the action by issuing a `Queue scroll` command in the opposite direction together with the required amount of scrolling.

### #WCLICK

True when the user has clicked on an open user-defined window behind the top window and the top window has the "Allow clicks behind" attribute set. The `#WCLICK` event is sent to the control procedure for the top window, not the one that was clicked on. In this instance, `#EN` contains the name of the window on which the user has clicked, not a field name. The following example is a library control procedure used to set the Main file, depending on which window is clicked on.

```omnis
50. Library Control
-------------------
If #WCLICK
    If #EN = 'W_CONTACTS'
        Set main file {F_CLIENTS}
    Else If #EN = 'W_CALLS'
        Set main file {F_CALLS}
    End If
End If
```