# Set Access Dialog

This displays the Set access dialog.

- Click in the check boxes to deny access to the required groups of users

> **Note:** The check boxes in the lower half of the dialog box allow you to control the way in which Omnis treats a menu item when you install the menu on the menu bar. See Building Menus.

## Security in Procedures

You can test the `$userlevel` dot notation attribute or `#UL` hash variable in a procedure to determine the current security level. You are limited only by your creativity in using the level to implement security measures in your library. In this example, a general purpose delete procedure checks the user level before allowing a data file record deletion.