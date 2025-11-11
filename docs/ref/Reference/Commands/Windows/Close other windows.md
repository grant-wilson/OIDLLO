# Close other windows

Closes all open windows except the topmost window.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Close other windows
```

## Description

This command closes all but the top window. As windows are not automatically closed in Omnis, this command provides a convenient way to close all open windows except the top window.

## Examples

The following example demonstrates two approaches to closing all windows except the top one. The first approach manually iterates through a list of open windows and closes each one, while the second uses the `Close other windows` command:

```omnis
Local variable LL (List)
Set current list LL
Define list %%S1,%%S2
Build list of open windows
Yes/No message {Do it the long way?}
If flag true
   For each line in list from 1 to #LN step 1
      Close window [lst(%%S1)]
   End For
Else
   Close other windows  ; the easy way!
End If
```