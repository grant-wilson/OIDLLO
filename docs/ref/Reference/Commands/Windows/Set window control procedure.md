# Set window control procedure

Specifies the control procedure to be used with a particular window. Control procedures enable a library to make "intelligent" decisions about what to do next, depending on the user's action, for example, a specific keypress or mouse click.

**Platform:** All

**Parameters:** Number or Name/number (of procedure)

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Set window control procedure [format-name/]number [{procedure-name}]
```

## Description

`Set window control procedure` defines the procedure to be used with the current window both in and out of enter data mode. The control procedure identity is entered by double-clicking on the format name in the parameter box of the design screen. The required procedure can then be selected from a list.

If a window is to be used with a control procedure, the initialization procedure for the window should include the `Set window control procedure` command. The control procedure can be cleared with the `Clear window control procedure` command or changed by issuing another `Set window control procedure`.

As each window opens for the first time, the initialization procedure runs before the `#TOTOP` is sent. When a new window becomes the top window, its associated control procedure becomes active (if it has one). If you require a control procedure that remains in force for more than one window, use `Set library control procedure`.

The `Enter data` command passes control to the user so that data can be entered in the window. When the user clicks on OK or Cancel, control returns to the procedure. Without a control procedure, the designer has no control over the internal operation of the `Enter data` command and has no way of altering the normal processing flow.

Control procedures check the values of the message variables so that the activities of the user in the data entry window can be monitored and the normal response of the system altered. As each event is detected by Omnis, it is reported to the control procedures currently in force. If there is a procedure for the current field, the event is reported first to the field's procedure, then the window control procedure and finally, the library control procedure. A `Quit to enter data` command will prevent the event from being passed to any further procedures and return control to the window.

In any one of the three levels of control, an `SNA` command can be included to alter the normal enter data response. The last `SNA` command takes effect as the enter data window regains control.

## Examples

```omnis
Set window control procedure WIN/240 {WCP}
```

```omnis
240. WCP
--------
If #TOTOP
  ; Window comes to the top or is opened
  Set main file {FCUST}
Else If #CLOSE&#EDATA
  ; User closes window when in Enter data mode
  OK message {Can't close in Enter data mode}
  SNA Remain on current field
  Quit to enter data
End If
```

## See also

Set library control procedure