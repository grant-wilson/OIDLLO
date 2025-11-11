# SNA perform default action

This command cancels the effect of any earlier `SNA` commands. If no `SNA` command has been executed, there is no need for `SNA perform default action`.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
SNA perform default action
```

## Description

The `SNA perform default action` command restores the default behavior after any previous `SNA` commands have modified the standard action. This is particularly useful when you want to conditionally override an action but then allow the default behavior to proceed in certain cases.

## Example

The following procedure traps the Cancel event, turns it into an OK, and then returns to the default action (the original Cancel event):

```omnis
If #CANCEL
   SNA perform an OK
   SNA perform default action
End If
; This procedure performs a Cancel
```