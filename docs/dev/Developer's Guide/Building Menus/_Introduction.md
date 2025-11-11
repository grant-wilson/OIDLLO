# Building Menus

All Omnis applications have a menu bar that provides user-friendly access to the services of the application. Omnis automatically installs two standard menus, each with specific menu items:

- **File** — operations on files
- **Edit** — Cut, Copy, Paste, and OLE, DDE, and Publish and Subscribe menu items

In addition to these standard menus, you can build and install custom menus for your application using the techniques that this chapter describes.

## Menu Structure

A menu is a list of items that you pull down from a menu bar, from a higher-level menu item (hierarchical menu), or from a popup menu field (popup menu).

The menu consists of a title and a list of items optionally separated by dividing lines that let you group the items.

Each menu item can have a keyboard alternative, or shortcut key, that appears on the menu next to the menu item. Each line of the menu corresponds to a menu procedure, an Omnis procedure attached to the menu object. The title corresponds to procedure 0. You can have up to twenty items and dividing lines in a list, which correspond to the procedures 1-20 in the menu object. You can have a total of 501 procedures in the menu object, each of which can contain up to 120 commands.

## Toggle Settings

A setting is a yes-or-no menu item that tells you whether a particular feature is on or off, selected or not, or whatever. Omnis displays a check mark against a selected toggle item. You control this through the initial setting (see below) and through Omnis commands.

## Menu Objects as Procedure Containers

> **Note:** As noted in Designing a Client/Server Omnis Application above, you can code general procedures as menu procedures in a menu object that never gets installed in a menu bar, using the menu object as a general-purpose container for procedures used by other objects.

## Runtime Menu Control

You can install and remove menus from the menu bar. You can enable and disable (gray out) menus and menu items at runtime.