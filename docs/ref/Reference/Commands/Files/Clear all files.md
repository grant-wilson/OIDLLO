# Clear all files

This command clears the current record buffer of all files for all open libraries and all open data files, including any memory-only files. However, it does not clear the hash variables. Open windows are not automatically redrawn, so you must follow it with `Redraw windows` if you want the screen to reflect the current state of the buffer.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Clear all files
```

## Examples

```omnis
Find first
OK message {Value is [Field]}
Clear all files
OK message {Value is [Field]}
```