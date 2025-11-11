# Quit procedure

Quits the current procedure and returns control to the calling procedure.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Quit procedure
```

## Description

This command quits the current procedure and returns procedure control to the calling procedure, if any. When executed, the current procedure terminates immediately, and execution continues at the statement following the original `Call procedure` command in the calling procedure.

## Examples

```omnis
; 10. Calling procedure
Call procedure 12
OK message {Returned from call}

; 12. Called procedure
OK message {Called procedure}
Quit procedure
```

In this example, procedure 10 calls procedure 12. Procedure 12 displays a message and then uses `Quit procedure` to return control to procedure 10, which then displays "Returned from call".