Menus on the Menu Bar

You can install and remove menus in several ways.

q The Install Menu and Remove Menu pushbutton in the Format Browser

q The Install Menu item in the Modify menu
q Commands in procedures

To install a menu in the menu bar from the Format Browser,
•  Click on the menu object in the list of menu objects
•  Click on the Install Menu pushbutton

As a short cut, you can also
•  Double-click on the menu object in the list of menu objects if you’ve set the preference to do that

To remove a menu from the menu bar from the Format Browser,
•  Click on the menu object in the list of menu objects
•  Click on the Remove Menu pushbutton

If you are currently editing a menu object,  you can use the Modify>>Install Menu item to install the menu
in the menu bar.

There are several Omnis commands you can use in procedures to affect menu objects:
q Install menu

installs a menu in the menu bar

q Remove menu

removes a menu from the menu bar

q Disable menu line

grays out a menu line in a particular menu

q Enable menu line

turns on a grayed out menu line in a particular menu

q Check menu line

put a check mark next to a setting

q Uncheck menu line

remove a check mark from a setting

There are other, specialized menu commands that you can use as well; see the Menu group in the Omnis
Reference manual.

(cid:112)(cid:32) To disable an entire menu on the menu bar, use the command Disable menu line with line
0.  For example, if you have installed a custom menu called mClientReports on the menu
bar, you can disable it with this command:

Disable menu line mClientReports/0
(cid:73)(cid:32) You can call a procedure, enable menu items, or disable menu items in standard menus

such as *File, *Edit, *Design, and so on in exactly the same way as you would one of your
own procedures.  When you enter the command, the procedure editor lists the various
menu items as choices in a scrolling list, as the figure shows.  When you choose
commands or fields which act on menus, the menu list displayed contains first all the
custom menus and second the standard menus prefixed by an asterisk.  In Omnis
commands, the asterisk is part of the menu name.

