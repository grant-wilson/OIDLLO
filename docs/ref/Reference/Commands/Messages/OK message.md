# OK message

Displays a message dialog with an OK button that halts procedure execution until the user responds.

**Platform:** All

**Parameters:**
- `High position` - Positions the dialog higher on the screen
- `Large size` - Increases the dialog size
- `Sound bell` - Plays a system sound when the dialog appears
- `Message (text)` - The message text to display

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
OK message [([High position][,Large size][,Sound bell])] {message}
```

This command displays the specified message and waits for the end-user to click the OK button before continuing. Procedure execution is halted temporarily.

## Examples

```omnis
OK message {Flag is [#F], CFIELD=[CFIELD]}
```