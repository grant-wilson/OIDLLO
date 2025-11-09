# Clear library control procedure

This command clears the library control procedure for the current library while leaving any window control procedures in force. When used in a reversible block, the library control procedure can be disabled temporarily.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Clear library control procedure
```

## Description

The `Clear library control procedure` command removes the library control procedure for the current library. Window control procedures remain unaffected and continue to function normally.

When this command is used within a reversible block, the library control procedure is temporarily disabled for the duration of that block. Once the reversible block ends, the library control procedure is automatically reinstated.

## Examples

```omnis
Begin reversible block
  Clear library control procedure
End reversible block
Call procedure PROCESS/1 {New algorithm}
; now the library control procedure is reinstated
```