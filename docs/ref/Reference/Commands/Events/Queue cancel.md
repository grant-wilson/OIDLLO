# Queue cancel

Queues a "cancel" event as if the user had clicked the Cancel button or pressed the Cancel key combination (Ctrl+Break on Windows or Cmd+Period on macOS).

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Queue cancel
```

This command queues a "cancel" event as if the user had clicked on the Cancel button or pressed the Cancel key combination. The command takes no parameters and can be used to programmatically trigger a cancel action in your application.

## Examples

**Example 1: Timer procedure to cancel enter data**

```omnis
; Set timer to trigger cancel after 120 seconds
Set timer procedure (120 sec) Win/100 {Timer}

; Main code
Prepare for edit
Enter data
Update files if flag true

; Timer procedure for Win/100
Queue cancel
```

**Example 2: Queue cancel and close on window close**

```omnis
If #CLOSE&#EDATA
    SNA do not perform default action
    Queue cancel
    Queue close
End If
```