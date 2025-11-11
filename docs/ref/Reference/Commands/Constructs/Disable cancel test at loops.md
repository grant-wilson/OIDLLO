# Disable cancel test at loops

This command prevents Omnis from quitting a loop when the user presses Ctrl-Break in Windows or Cmd-Period on macOS.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Disable cancel test at loops
```

## Description

Normally, when a `Repeat` or `While` command is executed, Omnis tests for a break command. Additionally, periodic Cancel tests are performed during lengthy commands such as searches and Build lists operations. The `Disable cancel test at loops` command is used to turn off this test when updating files, for example.

When this command is active, Cancel keys and clicks on a Cancel pushbutton are ignored even if a working message with a Cancel box is included in the procedure. The `If canceled` command can be used to include an explicit check for Cancel within the loop.

The command is reversed with an `Enable cancel test at loops` command, whenever a new library is selected, or if placed in a reversible block.

## Examples

```omnis
; This deletes all records where code = 'ABC'
Calculate CODE as 'ABC'
Find on CODE
Disable cancel test at loops
While flag true
    Working message (Repeat count)
    Delete
    Next on CODE (Exact match)
End While
```