# Yes/No message

Displays a dialog box with a message and Yes/No buttons, waiting for user response before continuing execution.

**Platform:** All

**Parameters:**
- `High position` - Positions the dialog higher on screen
- `Large size` - Displays the dialog in a larger size
- `Sound bell` - Plays a system sound when the dialog appears
- `Message` - The text message to display (required)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Yes/No message [([High position][,Large size][,Sound bell])] {message}
```

This command displays a dialog box containing a specified message and provides a Yes and a No pushbutton. It waits for the end-user to click one of the buttons before continuing. Procedure execution is halted temporarily. The Yes button is the default button and can, therefore, be selected by pressing the Return key.

A dialog box displaying a Yes/No message can be inserted at any appropriate point in a procedure. If the end-user clicks the Yes button, the flag is set; otherwise, it is cleared.

## Examples

```omnis
Yes/No message (High position, Large size) {Are you sure you want to increase [NAME]'s credit ?}
If flag true
  Call procedure INV/45 {Increase credit}
End If
```