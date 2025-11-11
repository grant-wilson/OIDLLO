Setting the Next Action

If you want to replace the default action with another action, you can use an SNA command in a control
procedure to do so.  Here is a control procedure that detects when a user presses Return or clicks on OK
and modifies the response to the event by setting the next action to “do a TAB”.

If #OK

SNA perform a tab

End If

This control procedure effectively intercepts the event, throws it away, and substitutes Tab.

In a series of SNA commands, the last SNA command is the one that sets up the action for Omnis to take
when the procedure quits.

This procedure detects a click on a list field, loads the CRB from the list, and then cancels Enter data mode.
It uses message variables and SNA commands.

If #DCLICK

Set current list {#EFLD}

Load from list{#L}

SNA perform a Cancel

Close window LIST_OF_CLIENTS

Redraw numbered fields 1 to 2

End If

The various SNA commands include:
q SNA remain on current field
q SNA perform a tab
q SNA perform a shift-tab
q SNA perform an OK
q SNA perform a Cancel
q SNA set current field
q SNA perform command
q SNA perform default action

