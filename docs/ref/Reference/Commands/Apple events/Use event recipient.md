# Use event recipient

Sets the event recipient by specifying a previously assigned recipient tag.

**Platform:** macOS

**Parameters:** `recipient-tag` (optional)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```
Use event recipient {recipient-tag}
```

## Description

This command sets the event recipient by specifying the recipient tag. The named event recipient must be currently available on the network; that is, its name must be on the System 7 Application menu.

When Omnis is launched, the recipient defaults to Omnis, that is, events are sent to itself. In the same way, if you use this command without a parameter, the recipient reverts to Omnis.

The following example shows the difference between the `Use event recipient` command, which is used with a tag previously assigned by the user with `Prompt for event recipient`, and `Set event recipient`, which takes a local application name as a parameter and turns it into a recipient tag.

## Examples

```omnis
Prompt for event recipient {MyApp1}
; Prompt user and select application
; do something with 'MyApp1'
Set event recipient {Microsoft Excel}
; This is the name of a current application,
; as shown on the Apple Application menu
; do something in 'Microsoft Excel' for example
Use event recipient {MyApp1}
; go back to the tagged recipient,
; previously prompted for do something else.
; Finally go back to Omnis by resetting
; recipient with no prompt
Use event recipient
```

## See also

- `Prompt for event recipient`
- `Set event recipient`