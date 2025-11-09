# Set event recipient

Specifies the name of the application to which subsequent Apple events are to be sent.

**Platform:** macOS only

**Parameters:** Application name (optional)

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Set event recipient [{('application-name')}]
```

This command specifies the name of the application to which subsequent Apple events are to be sent. The application set as the event recipient with this command must be currently available on the network; that is, its name must be on the System 7 Application menu. The name of the application becomes the "recipient tag" by which you can select it from all the current event recipients.

When Omnis is launched, the recipient defaults to Omnis, that is, events are sent to itself. In the same way, if you use this command without a parameter, the recipient reverts to Omnis.

The program name is the name which appears in the System 7 Application menu, and if a match is found, the flag is set. When the application name is entered, spaces and the case of the name are ignored; if no exact match is found but the name occurs within one of the process names on the menu, it is counted as a match. This allows trivial differences, such as version numbers, to be ignored. The program name is then stored in this form as an event recipient, as seen in a list created with `Build list of event recipients`.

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

- `Use event recipient`
- `Prompt for event recipient`
- `Build list of event recipients`