# While calculation

This command starts a `While...End While` loop which continues while a calculated condition remains true. When the condition is not satisfied, the procedure jumps out of the loop and executes the first command after the closing `End While` command.

**Platform:** All

**Parameters:** Calculation

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```
While calculation
```

## Description

A `While calculation` loop evaluates a calculated condition at the beginning of each iteration. The loop continues executing as long as the condition remains true. Once the condition evaluates to false, control passes to the first command following the corresponding `End While` command.

A loop that begins with a `While` command must terminate with an `End While`, otherwise an error occurs.

## Examples

```omnis
While PAID='YES'
  Call method $cinst.$minv/10 {Delete old records}
  Next
End While
```

## See also

- `End While`
- `While flag false`
- `While flag true`