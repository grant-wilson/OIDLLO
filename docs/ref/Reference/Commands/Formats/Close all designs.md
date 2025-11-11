# Close all designs

This command closes all the design windows.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Close all designs
```

When executed, `Close all designs` closes all open design windows in the Omnis Studio IDE.

## Examples

```omnis
If #CLICK
   Close all designs
   Call procedure 99 {Setup options}
End If
```