# Menu Installation and Initialization

Omnis allows menus to be installed flexibly on the menu bar, as hierarchical menus, or as popup menus. The same menu can be installed multiple times as needed. However, there is a limit of approximately 190 menus that can be in use simultaneously. If a menu is installed more than once, it only counts once towards this limit.

**Platform:** All

## Initialization Procedure

The first procedure line of a menu format is called Procedure 0 or the "initialization procedure". It runs automatically when a menu is installed on the menu bar.

## STARTUP Menu

A menu format named `STARTUP` is installed automatically when a library is launched. The `STARTUP` menu can be used to install other menus, open windows, and generally initialize the library ready for use.

To prevent the `STARTUP` menu from being installed, hold down the Alt key (Windows) or Option key (macOS) when the library is launched. This is useful if procedure zero of the `STARTUP` menu contains a fatal error.