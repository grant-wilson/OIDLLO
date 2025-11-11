If $clib.$userlevel>3

OK message {Your security level is not allowed to delete data}

Quit procedure

End If

Delete with confirmation {Are you sure you want to delete?}

Security Strategy

A complete password-protection scheme has several elements:
q Restrict access to the Design, Modify, Preferences and Utilities menus
q Restrict access to line 0 of a menu, graying out the menu for a specific security level
q Restrict access to a particular option in a menu, graying out the menu item for a specific security level

(see Building Menus)

q Test the value of $userlevel or #UL in procedures and disable menus, menu items, tool bar pushbuttons,

or any other functions

(cid:73)(cid:32) See the sections above on Locking a Library and Protecting an Object for additional

security features and tactics.

