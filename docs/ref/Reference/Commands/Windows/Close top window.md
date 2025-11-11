# Close top window

Closes the topmost window in the window stack.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Close top window
```

This command closes the top window in the window stack. Since windows are not automatically closed in Omnis, this command is used to explicitly close the topmost window. No error occurs if there is no window open.

## Examples

```omnis
OK message {Top window is [#TOP] 2nd is [sys(51)]}
Close top window
OK message {Top window is [#TOP]}
```