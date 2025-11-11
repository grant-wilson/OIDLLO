# Test if command available

Tests whether a specified command (menu option) in a standard built-in menu is available and active.

**Platform:** All

**Parameters:** Menu name/number (of standard built-in menu line), optional procedure name

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Test if command available menu-name/number [{procedure-name}]
```

## Description

This command tests whether the specified command (menu option) in a standard built-in menu is available and active. It does not test user-defined menus. The menu does not have to be installed to be available.

The flag is set if the specified menu option is available and active, and cleared if not. The standard menus are prefixed with an asterisk whenever they are listed in the parameter list and are: `*File`, `*Edit`, `*Design`, `*Utilities`, and so on. Specifying `*Menu/0` tests whether the entire menu is available. Certain menus, such as `*Design`, are not available in a runtime Omnis.

## Examples

```omnis
Test if command available *File/11050 {Change data file}

If flag true
   Call procedure *File/11050 {Change data file}
End If
```