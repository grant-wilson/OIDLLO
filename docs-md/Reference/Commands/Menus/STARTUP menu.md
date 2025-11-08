The same menu can be installed either on the menu bar, as a hierarchical menu, or as a popup menu, and as
many times as is required. However, there is a limit of about 190 menus which can be in use at one time. If
a menu is installed more than once, then it only counts once towards the limit.

Initialization procedure
The first procedure line of a menu format is called Procedure 0 or the "initialization procedure". It is run
automatically as a menu is installed on the menu bar.

STARTUP menu
A menu format named STARTUP is installed automatically when a library is launched. The STARTUP
menu can be used to install other menus, open windows, and generally initialize the library ready for use.
To stop the STARTUP menu being installed the Alt key in Windows or the Option key on the Macintosh
must be held down when the library is launched. This is useful if procedure zero of the STARTUP menu
contains a fatal error.

