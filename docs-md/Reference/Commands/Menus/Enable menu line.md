Enable menu line

All

Platform:
Parameters:
Syntax:

Reversible:

YES
Number or name/number (of menu line)

Flag affected:

NO

Enable menu line [menu-name/]number [{procedure-name}]

This command enables the specified menu line. it reverses the Disable menu line command. However, a line
cannot be enabled either if it has been disabled because the user has no access to it or if there is no current
record. As a special case, enabling line 0 of a menu reverses a Disable menu line MENUNAME/0 which
disables the whole menu. The command clears the flag if the menu is not installed or if the line cannot be
enabled.
Test for menu installed {STARTUP}
If flag true

Enable menu line STARTUP/1 {Delete entries}

End If

