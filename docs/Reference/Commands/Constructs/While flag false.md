# While flag false

This command starts a `While...End While` loop which continues while the flag is false. While the condition is false, a command or a series of commands is executed until the condition becomes true, at which time the first command after the closing `End While` command is executed.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
While flag false
  ; commands
End While
```

A loop which begins with a `While` command must terminate with an `End While`, otherwise an error occurs.

## Example

```omnis
While flag false
  Yes/No message {Do you want to stop?}
End While
OK message {Glad to be out of that}
```