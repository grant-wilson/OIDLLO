# Queue OK

Queues an "OK" event, simulating the user clicking on the OK button or pressing the Enter key.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Queue OK
```

This command queues an "OK" event. It simulates the user clicking on the OK button or pressing the Enter key.

## Examples

Example 1: Trapping the Tab event and issuing an OK event in a field procedure:

```omnis
; This field procedure traps the Tab event
; and issues an OK event
If #TAB
    Queue OK
End If
```

Example 2: Handling a close event with data validation:

```omnis
If #CLOSE&#EDATA
    SNA  ; do not perform default action
    Queue OK
    ; this finishes Enter data nicely
    Queue close
End If
```