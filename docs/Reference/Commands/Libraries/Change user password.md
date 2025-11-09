# Change User Password

This command opens the Password dialog which allows the user to change their user password. The menus are redrawn. Lists and variable values (apart from `#UL`) are unaffected.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Change user password
```

## Description

If the current user is master, passwords can be changed. In addition, the command gives the user the choice of using another password to re-enter the design library at a different user level, thus gaining access to different areas of the library. If a user re-enters at a different level, the value of `#UL` will change (within the range 0â€“8) to reflect that new user level.

## Examples

```omnis
Test for menu installed {Options}
If flag false
  Yes/No message {Options menu must be installed to continue with this operation. You must re-enter as master user. Re-enter?}
  If flag true
    Change user password
  End If
  Quit all procedures
End If
```