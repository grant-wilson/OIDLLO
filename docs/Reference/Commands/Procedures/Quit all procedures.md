# Quit all procedures

This command quits all procedures that are running. If the command is executed during a procedure which has been called, Omnis quits both the current procedure and the calling procedure.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Quit all procedures
```

## Description

When `Quit all procedures` is executed, it immediately terminates all running procedures in the call stack. This includes both the current procedure and any calling procedures that invoked it.

## Examples

```omnis
; 10. Calling procedure
Call procedure 12 {Called procedure}
OK message {This doesn't run}

; 12. Called procedure
Quit all procedures
```

In this example, when procedure 12 executes `Quit all procedures`, both procedure 12 and the calling procedure 10 are terminated. The `OK message` command in procedure 10 never executes.