# Queue quit

Queues a quit event that simulates the user selecting the Exit/Quit option in the File menu.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Queue quit
```

This command queues a quit event, simulating the user selecting the Exit/Quit option in the File menu. In enter data mode, a `Queue OK` or `Queue cancel` should precede a `Queue quit` to close the enter data correctly.

## Examples

```omnis
; Button procedure to terminate data entry and quit
If flag true
    Queue OK
    Queue quit
Else
    Queue cancel
    Close top window
End If
```