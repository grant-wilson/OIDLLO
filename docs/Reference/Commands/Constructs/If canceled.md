# If canceled

This command tests whether a Cancel function has been selected and branches if false. The condition is true if either a working message Cancel button is clicked, or the Escape key (in Windows) or Cmd-period (on the macOS) is pressed. The condition is false if none of these events happens. If `Enable cancel test at loops` is switched on, a loop may detect a Cancel and quit all procedures before it is detected by an `If canceled` command.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
If canceled
```

## Details

When a Cancel function is triggered, this command evaluates to true, allowing you to branch your code to handle the cancellation appropriately. Common Cancel triggers include:

- Clicking the Cancel button in a working message dialog
- Pressing the Escape key (Windows)
- Pressing Cmd-period (macOS)

Note that if `Enable cancel test at loops` is switched on, loops may detect and respond to Cancel events before an `If canceled` command can process them, potentially causing all procedures to quit immediately.

## Examples

```omnis
Disable cancel test at loops
Working message (Cancel box)
Repeat

Redraw working message
If canceled

Sound bell
OK message {Procedure Terminated.}
Quit procedure

End If

Until flag false
```

## See also

`Disable cancel test at loops`