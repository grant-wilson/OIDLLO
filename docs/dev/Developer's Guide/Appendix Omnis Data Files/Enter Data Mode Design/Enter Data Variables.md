# Enter Data Mode Design

Data entry in Omnis enter data mode involves opening a window and choosing an option from the Commands menu such as Find, Edit, Insert, and so on. This is typically how you would start testing your library before all the menus and control procedures have been written. In some libraries it may not be necessary to design special menus and write control procedures at all. However, you will soon find that by increasing the control the library has over the data entry process, the library becomes easier to use.

When you are entering data directly into an Omnis data file, Omnis forces you to choose a mode, such as Insert or Edit, before using the Enter data command to activate fields on the window for data entry.

## Enter Data Mode

Enter data mode is the operating state used by Omnis which allows the user to tab into entry fields and modify the contents of any enabled fields on the window. Enter data mode is terminated when the user clicks on OK or Cancel. In procedures, the `Enter data` command initiates Enter data mode on the open windows and stops procedure execution until the user indicates that the fields are complete by pressing OK or Cancel.

## Enter Data Variables

If you use the techniques described in the main text and make maximum use of message variables, your control procedures will execute at optimum speed. However, even more subtle degrees of control are possible by testing the Enter data variables: `#EF`, `#EN`, `#ER`, `#MFIELD`, and `#EM`.

Omnis is continually processing events, both in and out of Enter data mode. Each time the user clicks on a window, field, close box, etc., the event sets up values of `#EF`, `#EN`, `#ER`, `#MFIELD`, and `#EM` to describe the user's action and the response which Omnis will make to it. The field and control procedures defined in the library are called as part of the event processing loop and, within these procedures, you can change the values of `#ER` before Omnis takes action.

### #EF

A read-only variable which stores the number of the current field.

### #EN

A read-only variable which stores the name of the current field.

For a pushbutton field, `#EN` contains the button procedure number. For a list field, `#EN` contains the list name and, providing the current list is set correctly, `#L` contains the selected line number. For a `#WCLICK` event, `#EN` is the name of the selected window.

### #MFIELD

A read-only variable that stores the number of the field associated with the current event.

This is not necessarily the same as `#EF` because you can trigger events for other fields while the edit cursor remains in the 'current' field, for example, via a mouse over event.

### #EM

A read-only variable which stores a number which represents the mode of Omnis after responding to an event. A value of `1` represents the mode where the user is to be allowed to enter data in the field with field number `#EF`.

### #ER

This read/write variable determines the next action to be performed (the result) by Omnis.

Its value can be changed by a control procedure to alter the next action in the enter data process. The enter data variables `#EM` and `#ER` hold the same information contained in the message variables. For example, you could express the `If #CANCEL` test as:

```omnis
If #ER=7
```

The next action can be altered by changing `#ER`, so the SNA perform a tab command could be replaced by:

```omnis
Calculate #ER as 4
```

For a full description of `#EM` and `#ER`, please refer to the Omnis Reference manual. As mentioned before, `#EM` and `#ER` have their equivalent message variables. `#EM` and `#ER` are retained largely for compatibility with earlier versions of Omnis.