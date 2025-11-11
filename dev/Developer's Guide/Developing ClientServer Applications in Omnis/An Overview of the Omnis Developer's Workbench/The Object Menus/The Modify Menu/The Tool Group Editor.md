# The Tool Group Editor

A tool bar is an area of the Omnis window to which you can attach tool groups. Each window or menu has one tool group; it can install this in a tool bar or as a floating tool bar, and each group can have many pushbuttons. Each pushbutton has an associated procedure. Each pushbutton executes its procedure when you click on the pushbutton. The drop list is a special control that gives you a dropdown list in the tool bar, with each item on the list being associated with a command. You can also have spacers, or blank spaces, between tools. Once you have developed windows and menus with procedures, you can call the procedures by attaching them to pushbuttons.

The user can drag tool groups from one tool bar to another in the Omnis window, or even drag them out of the tool bar to become a floating tool group if you give them that option.

A tool bar is in a way a graphical version of the menu bar.

## The Modify Toolgroup Dialog

The Modify Toolgroup dialog (the tool bar editor) has a tool bar at the top, lists of icon groups, icons, and procedures, and a series of attributes to set for the groups and tools.

### Tool Bar

The tool bar at the top lets you build the tool group for the window or menu by dragging pushbuttons (icons) in and out of the bar. Unlike the main tool bars, it can accommodate only one group at a time. You can move icons by dragging them around in the bar. You can remove an icon by dragging it out of the bar. You can replace an icon with another one by selecting it, then double-clicking on another icon in the list.

### Available Groups List

The Available groups list shows a set of groups of icons. To see a particular set of icons, you select the group from this list. You can combine icons from different groups in your tool group.

### Initial Toolbar Location

You can specify the top, left, right, or bottom tool bar as the location for the group with the Initial toolbar dropdown box. Omnis automatically installs the group in that tool bar when you install the group using the `Install toolgroup` and `Remove toolgroup` commands in your startup procedure for the window or menu. You can add a parameter to install the tool group in any tool bar.

### Floating Tool Groups

The Can become floating check box lets you allow the user to move the installed group from tool bar to tool bar, or to separate it out into a floating tool bar. In a floating tool bar, the optional Group name becomes the title for the tool bar, which is otherwise blank.

> **Note:** When the user makes a tool group float, removing the tool bar has no effect on the floating group of pushbuttons. You must explicitly remove the tool group to close this floating group of tools.

### Available Icons List

The Available Icons list shows a set of icons. Omnis always provides the Separator and Droplist icons at the top of this list. You can drag the icon from the list and drop it into the tool bar at the top of the editor in the location where you want it to appear.

> **Note:** The file `OMNISPIC.DF1` contains the groups of icons that you can use for pushbuttons; this file must be in the same directory as the Omnis executable.

## Setting Pushbutton Options

To set the options for a particular pushbutton:

- Select the pushbutton you want to set by clicking on it in the tool bar group at the top of the editor

### Tool Name and Button Text

The Tool name field lets you name the pushbutton for reference in procedure commands. The Button text field lets you attach a string to the pushbutton; if you turn on the `$showtext` option with a dot notation expression or the `Show toolbar` command, Omnis displays this string in the pushbutton as well as the icon.

### Control Types

There are four kinds of controls:

#### Command
Executes an Omnis procedure; you can disable the command by checking the Initially disabled check box.

#### Toggle
Toggles a setting (like a check box); you can make it initially true by checking the Initially true check box.

#### Group
Offers a choice between several options (like a radio button); you can set one of several pushbuttons in the group to be the Initial choice by checking that check box; checking another pushbutton as the Initial choice makes that one the choice.

#### DropList
Drops down a list of commands from one of the built-in list variables, `#L1`-`#L8`, which you enter in the List name field.

### Associating Procedures

To enter the procedure or a library list variable to associate with the pushbutton:

- Select the procedure from the Procedure to call list, which shows not only all the current window procedures but all procedures in Omnis, including the standard menu items.

> **Note:** You can also type in the name in the Number or name/number field.

## Saving Changes

At any time, you can click on the Revert pushbutton to cancel a change and go back to what you had before you made the change. Cancel removes the dialog box without applying any of the changes you have made; OK makes the changes to the window or menu, which become final when you save the window or menu or close the design window.

## Additional Notes

> **Note:** You can use dot notation to access the menu or window tool group, but you cannot see the list of available icons nor can you build tool groups dynamically at run time.

You can use the `Show toolbar` and `Hide toolbar` commands to show and hide tool bars from procedures.