# Test for window open

Tests whether a specified window is currently open and sets the flag accordingly.

**Platform:** All

**Parameters:** Window name

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Test for window open {window-name}
```

This command checks whether the specified window is open. If the window is open, Omnis sets the flag to true; otherwise, the flag is cleared to false. Windows are opened with the `Open window` command.

## Examples

```omnis
Test for window open {WHELP}
If flag false
    Open window WHELP
End If
```