# Disable automatic publications

Disables the automatic publication of all published fields that have been set up with publisher options.

**Platform:** macOS

**Parameters:** None

**Reversible:** YES

**Flag affected:** YES

**Syntax:**
```omnis
Disable automatic publications
```

This command turns off the automatic publication of all published fields. It affects only those fields which have been published automatically, that is, whose publisher options have been set up. The command can be reversed by using `Enable automatic publications` and if used within a reversible block, the `Disable automatic publications` command is reversed, restoring the automatic publications to their former state when the procedure terminates.

When a library is launched, automatic publications are enabled. The command clears the flag and does nothing if System 7 is not running. If System 7 is running, the command sets the flag.

## Examples

```omnis
Publish field CNAME {HD80:Public:Sales-Name}
Publish field CTOTAL {HD80:Public:Sales-Total}
Set publisher options (Publish on save) {CNAME,CTOTAL}
..
Disable automatic publications
Prepare for edit
Enter data
Update files if flag set
Enable automatic publications
```