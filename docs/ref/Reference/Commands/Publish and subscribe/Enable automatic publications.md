# Enable automatic publications

Enables the automatic publication of all published fields that are configured to publish on save.

**Platform:** macOS only

**Parameters:** None

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Enable automatic publications
```

This command turns on the automatic publication of all published fields. It affects only those fields which have been published automatically, that is, whose publisher options have been set up as Publish on save.

The command can be reversed by using `Disable automatic publications`. If used within a reversible block, the `Enable automatic publications` command is reversed, restoring the automatic publications to their former state when the procedure terminates.

When a library is launched, automatic publications are enabled. If System 7 is not running, the command clears the flag and does nothing.

## Examples

```omnis
Publish field CNAME {HD80:Public:Sales-Name}
Publish field CTOTAL {HD80:Public:Sales-Total}
Set publish options (Publish on save) {CNAME,CTOTAL}
..
Enable automatic publications
Prepare for edit
Enter data
Update files if flag set
Disable automatic publications
```