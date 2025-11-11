# SNA perform command

Calls a standard built-in menu option after detecting a user-generated event such as a mouse click.

**Platform:** All

**Parameters:** Name/number (of menu procedure, but not user-defined menu)

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
SNA perform command menu-name/number [{procedure-name}]
```

This command calls a standard built-in menu option after detecting a user-generated event such as a mouse click. Procedures from user-defined menus, for example, your `STARTUP` menu, cannot be called. 

If the command specified is not available because the menu is unavailable, the `SNA perform command` has no effect. Certain menus are not available in runtime mode, for example, the Design menu.

## Examples

```omnis
; Library Control Procedure
If (#EF=2)&(#CLICK)
  SNA perform command *Edit/11001 {Undo}
End If
```