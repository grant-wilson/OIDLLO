# Popup and Hierarchical Menus

Once you have defined a menu, you can install the menu as a popup menu in a window or as a hierarchical menu within another menu.

## Installing a Popup Menu

To install a menu as a popup menu:

1. Double-click on the window name in the Format Browser to edit the window
2. Place a popup menu field on the window, setting the attributes as required
3. Set the menu name attribute with the name of the menu you want to pop up

Lines in popup menus on a window are subject to exactly the same `Enable` and `Disable` commands as menus on the menu bar.

## Pop Up Menu Command

You can use the `Pop up menu` command to pop up a menu at any point in a procedure. You can use the `Pop up menu from list` command to build the menu from a list; you must then act on the selected line in some way in your procedure. See the Omnis Reference manual for details.

## Hierarchical Menus

You can also install menus within menus (hierarchical menus) by putting the `Install hierarchical menu` command into the procedure for the parent menu item. See the Omnis Reference manual for details.