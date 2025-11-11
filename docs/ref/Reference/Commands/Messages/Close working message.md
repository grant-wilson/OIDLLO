# Close working message

Closes the currently displayed working message window.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Close working message
```

This command closes the current working message. No error occurs if there is no working message displayed. Working messages close themselves when procedures stop running and control returns to the user.

Once a working message is displayed, a call to another procedure leaves the message on the window. The message is not cleared automatically until the first procedure ends.

## Examples

```omnis
Working message {[#1]}
OK message {It's still there}
Call procedure 21
; Working message is still there
Close working message
OK message {It's gone}
```