# Build list of event recipients

This command builds a list of Apple event recipients in the current list.

**Platform:** macOS

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Build list of event recipients
```

## Description

This command builds a list of Apple event recipients. The list is built in the current list for which the columns must have been defined.

The list requires two columns:

- **Column 1:** Recipient tag
- **Column 2:** Application name

At any one time, a user may have multiple recipients. The command builds a list of recipient tags and application names that are currently known to Omnis, with one recipient tag per row of the list.

## Examples

```omnis
Begin reversible block
Set current list #L1
Define list {#S2,#S3}
Build list of event recipients
Redraw lists
End reversible block
```