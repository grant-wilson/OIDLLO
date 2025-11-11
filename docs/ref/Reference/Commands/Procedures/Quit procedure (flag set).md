# Quit procedure (flag set)

This command quits the current procedure and sets the flag so that the calling procedure can take a further action appropriate to the state of the flag.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Quit procedure (flag set)
```

## Description

Normally, a procedure ends with the state of the flag based on the last command which affected the flag. The `Quit procedure (flag set)` command allows you to explicitly quit the current procedure while ensuring the flag is set, regardless of previous command results. This enables the calling procedure to take appropriate action based on the flag state.

## Examples

```omnis
If CLBALN<>0
   OK message (Sound bell) {This client cannot be deleted}
   Quit procedure (flag clear)
Else If CLBALN=0
   Working message {Deleting [NAME]'s account}
   Delete
   Quit procedure (flag set)
End If
```