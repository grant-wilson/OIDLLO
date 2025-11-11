# Messages

Omnis provides several message commands that allow you to interact with the user by displaying dialog boxes and awaiting responses.

**Platform:** All

**Parameters:** Message text

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```
OK message {message-text}
Yes/No message {message-text}
No/Yes message {message-text}
Working message {message-text}
Redraw working message
Close working message
Sound bell
Help message {message-text}
```

## Description

Message commands present the specified message text in a dialog box and await the user's response. Different message types provide different interaction patterns:

- `OK message` displays a message with an OK button
- `Yes/No message` displays a message with Yes and No buttons (Yes is default)
- `No/Yes message` displays a message with No and Yes buttons (No is default)
- `Working message` displays a non-modal progress indicator
- `Redraw working message` refreshes the working message display
- `Close working message` dismisses the working message
- `Sound bell` plays the system alert sound
- `Help message` displays context-sensitive help

## Message Text

Breaks between lines (carriage returns) can be specified with the notation `//`. The number of message lines displayed is limited and depends on the size and type of message box chosen. You can select a High position for the message and choose a Large size for the dialog box. The `OK message` and `Yes/No message` commands can sound the bell when the message is displayed.

Square bracket notation allows field, variable, and flag values to be embedded in the message text.