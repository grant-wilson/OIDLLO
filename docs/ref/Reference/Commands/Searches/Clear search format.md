# Clear search format

This command clears the current search format so that a report can be printed using all records. This saves memory as it frees the memory required by the search format.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Clear search format
```

## Description

When this command is used in a reversible command block, the search format reverts to its former setting when the procedure terminates.

## Examples

```omnis
Set report name REPORT1
Set search name SITEMS_OS
Yes/No message {Do you want to use the search?}
If flag false
   Clear search format
End If
Print report (Use search)
```