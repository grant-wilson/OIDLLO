# Close window

Closes a specified window instance.

**Platform:** All

**Parameters:** Window name

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Close window window-name
```

This command closes the specified window, generating an error if the window is not open. 

By testing the message variable `#TOTOP`, a control procedure can detect when another window is brought to the top. The `#CLOSE` message variable can be used to trap window closure events initiated by the user (such as clicking the close button), but note that `#CLOSE` is not reported when a command or menu option closes a window programmatically.

To work around this limitation when you need to detect all window closures consistently, use the `Queue close` command instead of closing the window directly.

## Examples

The following example shows how a general library control procedure can be used to handle the closing of windows either by the mouse, procedure, or standard menu option:

```omnis
; Library Control Procedure
If #CLOSE & #EDATA
  ; traps window closure by mouse click not by procedure
  OK message {You can't close this window when in enter data}
  SNA remain on current field
  Quit to enter data
Else if #TOTOP
  ; traps all window-to-top events
  Call procedure [#TOP]/51 {Top window}
  ; Initializes conditions for the new top window
End If
```