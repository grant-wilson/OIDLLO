# End reversible block

Ends a reversible block of commands that will be automatically reversed when the containing procedure finishes.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
End reversible block
```

This command defines the end of a reversible block of commands. All reversible commands enclosed within the commands `Begin reversible block`/`End reversible block` are reversed when the procedure containing this block finishes. However, a reversible block in the initialization procedure of a window reverses when the window is closedâ€”not when the procedure is terminated as is normally the case.

See `Begin reversible block` for more information on reversible blocks.