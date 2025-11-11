# Control Procedures

You can use the `Set window control procedure` and `Set library control procedure` commands to make a specific procedure the control procedure.

You can use the `Quit to enter data` command to get out of the loop and go to the next queued event. When you use this command, Omnis stops processing the control procedures and the default action and goes to the next event. Judicious use of this command can dramatically speed up processing by eliminating steps in the event loop.

## Multiple Windows

If you are using multiple windows, it is usually necessary to give each window its own window control procedure. So, for each window, procedure 0 (the initialization procedure) includes the line:

```omnis
Set window control procedure WNAME/500 {Control}
```

You can use multiple windows for data entry provided that you define them to allow clicks behind, resulting in several control procedures being active. When you close a window, Omnis sends the `#CLOSE` message to the window control procedure, with `#TOP` holding the name of the closing window.

Normally, when a user clicks on another window, the first click brings the window forward. Omnis requires another click to activate, say, a pushbutton. In addition to Allow clicks behind, a window's attributes can also include Keep bringtofront clicks. In this case, the first click of the mouse brings the window to the fore and activates the pushbutton. By including this attribute, you could, for instance, provide a set of help buttons on another window.

### Window Navigation

The `#TOP` variable always stores the name of the top window. Using `#TOP` you can monitor the actions of the user when several windows are open at once. The functions `sys(50)`, `sys(51)`, and so on return the names of the open windows, starting at the top. `Sys(51)` is particularly useful in that it is the second window down—the previous top window. A test for only one window open is simply `len(sys(51))`: if it returns 0, there is only one window open (`sys(50)`).

### Window Click Events

`#WCLICK` is true when the user clicks on another window, `#TOP` contains the name of the window that will go behind and `#EN` the new top window. A typical library control procedure is:

```omnis
If #WCLICK
  If #EN='win1'
    Set main file {F_CLIENTS}
  Else If #EN='win2'
    Set main file {F_CONTRACTS}
  End If
End If
```

The following library control procedure traps the condition where the user attempts to close the last remaining window. `Sys(51)` returns the name of the window second to the top.