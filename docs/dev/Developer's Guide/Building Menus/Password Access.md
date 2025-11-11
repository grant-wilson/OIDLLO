# Password Access

Omnis allocates eight levels of security to users. The **File >> Password** menu item lets you set up passwords for a library so that as a user launches the library and types in the password, the library knows which level of access to give to the user. Setting up passwords for a library is described fully in Chapter 11. You can use these access levels and passwords to restrict access to menu items by setting the level of access required for a specific menu item.

## Setting Access Levels

To set access levels for a menu item:

- Double-click on the line name for the procedure

**or**

- Place the cursor anywhere in the procedure for the menu item
- Select the **Modify >> Set Access** item

Omnis displays the **Set Access** dialog box.

- Select the appropriate check boxes to disable access to the required levels of user

> **Note:** Although Omnis uses the term "level" for the security categories, there is no ordering implied for menu items. That is, you must check all the boxes for levels you want to disable; checking one does not disable the levels under or over that level.

## Additional Options

The check boxes below the level check boxes are independent of your selection of levels:

### Disabled when no current record

Disable the menu item if there is no current record for the Main file (not relevant to client/server applications)

### Initially disabled

When Omnis installs the menu on the menu bar, the particular menu is grayed out or disabled, requiring an explicit `Enable menu line` command to enable the menu

### Initially checked

When Omnis installs the menu on the menu bar, the particular menu option has a check mark next to it; the `Uncheck menu line` command removes this mark

### Quit all procedures when line selected

When a user chooses the menu option, Omnis quits any procedures that are running at the time; equivalent to the `Quit all procedures` command