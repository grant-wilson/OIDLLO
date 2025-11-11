# Clear main file

Clears the main file record from the current record buffer without affecting values from other files.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Clear main file
```

This command clears the main file record from the current record buffer. The command does not clear the values taken from other files.

The `Clear main file` command does not redraw the window, so remember to include an explicit `Redraw windows` command if you want the screen to reflect the contents of the buffer.

The Prepare for update mode is unaffected.

```omnis
Clear main file
Redraw windows
```