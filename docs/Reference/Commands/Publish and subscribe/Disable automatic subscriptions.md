# Disable automatic subscriptions

Turns off the automatic update of all subscribed fields.

**Platform:** macOS only

**Parameters:** None

**Reversible:** YES

**Flag affected:** YES

**Syntax:**
```omnis
Disable automatic subscriptions
```

## Description

This command turns off the automatic update of all subscribed fields. It affects only those fields which have been subscribed automatically, that is, whose subscriber options have been set up. 

The command can be reversed by using `Enable automatic subscriptions`. If used within a reversible block, the `Disable automatic subscriptions` command is reversed, restoring the automatic publications to their former state when the procedure terminates. 

The command clears the flag and does nothing if System 7 is not running. If System 7 is running, the command sets the flag.

When a library is launched, automatic subscriptions are enabled.

## Examples

```omnis
Subscribe field CNAME {HD80:Public:Sales-Name}
Subscribe field CTOTAL {HD80:Public:Sales-Total}
Set subscriber options (Subscribe automatically) {CNAME,CTOTAL}
..
Disable automatic subscriptions
Prepare for edit
Enter data
Update files if flag set
Enable automatic subscriptions
```