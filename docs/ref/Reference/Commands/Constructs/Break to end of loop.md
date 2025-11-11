# Break to end of loop

Terminates a `Repeat` or `While` loop, passing control to the command following the `Until` or `End While` command.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Break to end of loop
```

This command terminates a `Repeat` or `While` loop, passing control to the command following the `Until` or `End While` command. An `If` command is usually placed before the `Break to end of loop` to determine the condition under which a break occurs.

## Examples

```omnis
Open window WClient
Set main file {FCLIENT}
Find first on SEQ
While SEQ<201
  Prepare for edit
  Enter data
  If flag false
    Break to end of loop
  End If
  Update files
  Next
End While
; To here if Enter data is canceled
```