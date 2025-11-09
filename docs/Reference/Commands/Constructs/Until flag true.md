# Until flag true

This command terminates the `Repeat`...`Until` conditional loop if the flag is true; execution continues with the command following the `Until` command. If the flag is false, execution continues with the command following the `Repeat` command.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Until flag true
```

## Description

The `Until flag true` command is used to end a `Repeat` loop when the flag condition evaluates to true. When the flag is true, the loop terminates and program execution continues with the command immediately following the `Until` command. When the flag is false, execution returns to the command following the `Repeat` command, continuing the loop.

## Example

```omnis
Repeat
  Working message (Repeat count)
  Yes/No message {End the loop?}
Until flag true
```

## See also

- `Repeat`
- `Until flag false`