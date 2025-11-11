You can assign the same passwords to levels 3 and 4, but restrict access to different menus for these levels. Later, you can change the password for one, making the different access take effect.

## Password Authentication

When someone loads the library, Omnis prompts for the password. The user enters a password, and Omnis finds the security level that corresponds to that password. If the user enters nothing and clicks OK, Omnis selects the first level it finds without a password.

The level appears in the global hash variable `#UL` for the design library and the dot notation attribute `$userlevel` for any library object. You can use these variables in procedures to do your own security checking in addition to the security on menus that Omnis provides (see below).

## Setting up Passwords

- Select the **File >> Password** menu item

Omnis displays the **Password for library** dialog, where *library* is the name of the library. For the master user, this dialog displays the **Change passwords** pushbutton; for other users, and when you are first entering your password, the dialog has no **Change passwords** pushbutton.

The first time you see the Password dialog, you are the master user, and you have no password.

- Click on **Change passwords**

This displays the **Change passwords and access** dialog. This dialog has a list of the security levels and a password field. You can enter your password of up to fifteen characters for the master security level (0).

If you click on another security level, the dialog changes to display a set of standard menus and a scrolling list of file format objects in the library. The master user always has access to all the menus; hence, the dialog does not display them for that user.

### To Restrict Access to a Security Level

- Enter a password and check or uncheck the various check boxes for the menus you want to enable or disable for this security level