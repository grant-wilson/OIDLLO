# Queue Commands and Enter Data Variables

## Queue Commands

- `Queue double click`
- `Queue keyboard event`
- `Queue OK`
- `Queue scroll`
- `Queue tab`
- `Queue quit`

### Queue Set Current Field Example

This example illustrates how you would direct the edit cursor to a particular field on the window. This procedure is behind the first entry field on the window.

```omnis
If #BEFORE & not(len(FIELD3))
   Queue set current field {C_NAME}
End if
```

### Queue Bring to Top Example

This example brings a window to the top and simulates a user clicking behind the current window.

```omnis
Queue bring to top {W_CLIENT}
```

## Enter Data Variables

Omnis is continually processing events, both in and out of Enter data mode. Each time the user clicks on a window, field, close box, etc., the event sets up values of `#EF`, `#EN`, `#ER`, `#MFIELD`, and `#EM` to describe the user's action and the response which Omnis will make to it. These are the enter data variables.

### #EF

A read-only variable that stores the number of the current field.

### #EN

A read-only variable that stores the name of the current field:
- For a pushbutton field, `#EN` contains the button procedure number
- For a list field, `#EN` contains the list name and, providing the current list is set correctly, `#L` will contain the selected line number
- For a `#WCLICK` event, `#EN` is the name of the selected window

### #MFIELD

A read-only variable that stores the number of the field associated with the current event.

ℹ️ This is not necessarily the same as `#EF` because you can trigger events for other fields while the edit cursor remains in the 'current' field, for example, via a mouse over event.

### #EM

A read-only variable that stores a number representing the mode of Omnis after responding to an event. See the Omnis Reference for codes.

### #ER

The next action to be performed by Omnis. You can set this variable to change the next action to take as an alternative to using the SNA commands.

ℹ️ The enter data variables `#EM` and `#ER` hold the same information contained in the message variables. For example, you could express the `#CANCEL` test as: