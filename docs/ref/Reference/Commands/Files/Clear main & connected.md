# Clear main & connected

This command clears the memory of current records from the main file and any files connected to the main file.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Clear main & connected
```

The windows are not automatically redrawn, so you must follow this command with a `Redraw windows` command if you want the screen to reflect the current state of the buffer.

Clearing files can be used to release locked records to other users.

## Examples

In the following example, the memory is cleared after Insert is canceled:

```omnis
Prepare for insert
Enter data
If flag false
  Clear main & connected
  Quit procedure
End If
```