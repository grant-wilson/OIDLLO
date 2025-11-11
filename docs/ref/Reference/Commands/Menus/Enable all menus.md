# Enable all menus

This command enables all menus and reverses the action of the `Disable all menus` command.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Enable all menus
```

## Description

This command enables all menus that were previously disabled using the `Disable all menus` command. Note that this command will not enable a menu that has been disabled by disabling line zero. Such menus can only be enabled by enabling line zero with the `Enable menu line` command.

User-defined windows with the "Enable menu bar" attribute turned off use a call to `Disable all menus` to prevent menu bar access.

## Example

```omnis
Disable all menus
Prepare for edit
Enter data
Update files if flag true
Enable all menus
```

## See also

- Disable all menus
- Enable menu line