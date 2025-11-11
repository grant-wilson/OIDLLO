# Report Configuration

To configure a report, you can:

- Print the report format object
- Set the sort fields for the report in the Sort Fields for Report window
- Set the parameters for the report in the Parameters for Report window

The concept of a current report is special to the Workbench. This sets the report that the next Print report command will use.

If you select a search, you can set and clear the search for any subsequent reports.

# The Attribute Inspector

The Attribute Inspector is a window that lets you examine the Omnis object tree (see the section on the dot notation in Omnis Programming—Data Structures; you will find it useful to study that section before trying to use the Inspector extensively). You can see and change the attribute values of any object; you can also see the dot notation expression for any object. The window also provides the Inspect magnifying glass pushbutton to see the attributes for any object in an open window.

> **Tip:** Using the Attribute Inspector to look at the dot notation for open window objects will assist you a great deal in understanding the notation and how to use it.

## Opening the Attribute Inspector

To display the Attribute Inspector window:

- Choose the Attribute Inspector menu item from the Design menu, or
- Press Ctrl/Cmnd-4

## Viewing Help Text

To show help text at the bottom of the main Attribute Inspector window:

- Click on **Show help text** or the checkbox beside it at the bottom of the window
- Pass the cursor over objects on the window to display the text

The **Show help text** item changes to **Hide help text**; repeat the action to toggle the help text off.

## Understanding the Attribute Inspector

The Attribute Inspector lists the attributes of the object appearing in the popup menu of the window. There are two kinds of objects in dot notation expressions: objects and groups of objects.

- For an object, the Attribute Inspector lists that object's attributes
- For a group, the Attribute Inspector lists that group's members

A line in the Attribute Inspector displays both the name and the value of the attribute or member.

## Navigating Objects

You can choose which object to look at in three ways:

- Use the Inspect pushbutton and point to an object in an open Omnis window
- Browse the tree upwards by using the popup menu of parents of the current object to navigate up and down the tree
- Browse the tree downwards by double-clicking on an object in the Attribute Inspector list of attributes to set that object as the current object

> **Note:** The Inspect pushbutton works only with open Omnis windows and does not inspect objects of the debugger, a design window, reports, search or file formats, menu bars, tool bars, tool bar controls, help bar, or background objects (`$bobjs`).