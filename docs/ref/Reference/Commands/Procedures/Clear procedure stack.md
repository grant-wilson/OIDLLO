```markdown
# Clear procedure stack

Cancels all calling procedures in the chain, removing all return points while continuing execution of the current procedure.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Clear procedure stack
```

## Description

This command cancels all calling procedures in the call chain. When `Clear procedure stack` is executed at the beginning of a procedure, it terminates all the procedures in the chain which called the current procedure, but without quitting the current procedure itself. Window and Library control procedures are not cleared.

As each procedure calls another, a return point is stored so that control can pass to the command following `Call procedure` as the called procedure terminates. When the current procedure terminates, control normally returns to the procedure which was running before it was called.

The `Clear procedure stack` command clears all these return points and is used in a procedure if the procedure commences a completely new operation. This command followed by a `Quit procedure` command is equivalent to `Quit all procedures`.

**Warning:** It is unwise to clear the procedure stack if local variables have been passed as fieldname parameters and you continue executing the current procedure. This will break all local variables on the stack.

## Examples

```omnis
; Procedure one
Calculate #1 as 1
Call procedure STARTUP/8 {Procedure eight}
; the following message never gets displayed
Calculate #1 as #1+1
OK message {#1=[#1]}
```

```omnis
; Procedure eight
Clear procedure stack
Calculate #1 as #1+1
; This message prints #1=2
OK message {#1=[#1]}
Quit procedure
```
```