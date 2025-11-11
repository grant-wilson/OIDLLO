# Setting the Next Action

If you want to replace the default action with another action, you can use an `SNA` command in a control procedure to do so. Here is a control procedure that detects when a user presses Return or clicks on OK and modifies the response to the event by setting the next action to "do a TAB":

```omnis
If #OK
   SNA perform a tab
End If
```

This control procedure effectively intercepts the event, throws it away, and substitutes Tab.

In a series of `SNA` commands, the last `SNA` command is the one that sets up the action for Omnis to take when the procedure quits.

This procedure detects a click on a list field, loads the CRB from the list, and then cancels Enter data mode. It uses message variables and `SNA` commands:

```omnis
If #DCLICK
   Set current list {#EFLD}
   Load from list{#L}
   SNA perform a Cancel
   Close window LIST_OF_CLIENTS
   Redraw numbered fields 1 to 2
End If
```

## SNA Commands

The various `SNA` commands include:

- `SNA remain on current field`
- `SNA perform a tab`
- `SNA perform a shift-tab`
- `SNA perform an OK`
- `SNA perform a Cancel`
- `SNA set current field`
- `SNA perform command`
- `SNA perform default action`