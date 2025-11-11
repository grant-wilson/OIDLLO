# SNA do not perform default action

This command ignores and does not perform the default action for an event. `SNA do not perform default action` is used to "swallow" an event, so that Omnis will not perform the default action and continue as if the event had not occurred.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
SNA do not perform default action
```

## Description

This command prevents Omnis from executing the default behavior associated with an event. When placed in an event handler, it effectively cancels the event while allowing your code to handle it in a custom way.

For example, you might use this command within the Window Control procedure for a data entry window to prevent the window from closing while in enter data mode. When the end-user attempts to close the window during data entry, you can present them with a message and use `SNA do not perform default action` to prevent the close window event from executing, keeping the window open.

## Examples

```omnis
If #CLOSE & #EDATA
    OK message (Sound bell) {Hit OK or Cancel before closing this window...}
    SNA do not perform default action
    ; the default action would have been to close the window
End If
```

## See also

This command behaves identically to the `SNA remain on current field` command.