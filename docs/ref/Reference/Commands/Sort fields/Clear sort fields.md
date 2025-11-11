# Clear sort fields

Removes the currently active sort fields from a list or query.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Clear sort fields
```

This command removes the sort fields that are currently active. This enables the data to be printed without any sorting taking place. Alternatively, the command removes the current sort fields so that new sort fields can be specified with the `Set sort field` command.

When this command is used in a reversible command block, the original sort values are restored at the end of the procedure.

## Examples

```omnis
Clear sort fields
Set sort field TITLE (Upper case)
Send to screen
Print report
```