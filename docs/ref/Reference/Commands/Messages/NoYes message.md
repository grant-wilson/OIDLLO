# No/Yes message

Displays a dialog box with a message and No/Yes buttons, waiting for user response and setting the flag accordingly.

**Platform:** All

**Parameters:**
- `High position` - Positions the dialog higher on screen
- `Large size` - Displays a larger dialog box
- `Sound bell` - Plays a sound when the dialog appears
- `Message` (text) - The message text to display

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
No/Yes message [([High position][,Large size][,Sound bell])] {message}
```

This command displays a dialog box containing a specified message and provides No and Yes pushbuttons. It waits for the end-user to click one of the buttons before continuing. Procedure execution is halted temporarily. The No button is the default button and can therefore be selected by pressing the Return key.

A dialog box displaying a `No/Yes message` can be inserted at any appropriate point in a procedure. If the end-user clicks the No button, the flag is cleared; otherwise, clicking Yes sets the flag.

## Examples

```omnis
No/Yes message {The balance in this account is now [#1].//Are you sure you want to increase the credit limit?}
If flag true
   Call procedure 50 {Increase credit}
End If
```