# While flag true

This command starts a `While...End While` loop which continues while the flag is true. While the condition is true, a command or a series of commands is executed until the condition becomes false, at which time the first command after the closing `End While` command is executed. 

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
While flag true
  [User commands]
End While
```

A loop which begins with a `While` command must terminate with an `End While`, otherwise an error occurs.

## Examples

In the following example, the loop continues until the `Next (Exact match)` command fails to find a match.

```omnis
Find on CODE (Exact match) {BR01}
Calculate #1 as 0
While flag true
  Calculate #1 as #1+CBAL
  Next (Exact match)
End While
```