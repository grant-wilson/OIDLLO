# Jump to start of loop

This command jumps to the `Until` or `While` command at the beginning of the current loop, skipping all commands after the jump.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Jump to start of loop
```

## Description

When used in a `While...End While` loop, the `Jump to start of loop` command jumps to the start of the loop so that Omnis can make the `While` test; the loop continues or terminates depending on the result of this test. In contrast, the `Break to end of loop` command automatically terminates the loop regardless of the value of the condition. 

Placing a `Jump to start of loop` command outside a loop causes an error.

## Example

```omnis
Repeat
  Next
  Prepare for edit
  Enter data
  If flag false
    Jump to start of loop
  End If
  Calculate TOTAL as CREDIT
Until TOTAL>10000
```

## See also

- Break to end of loop