# Inspecting Fields and Variables

One of the most common actions you take while debugging is to find out what value some field or variable has. Omnis gives you several tools to help you find out what is going on in your program.

## Field Popup

You can make a Field popup menu appear by right-clicking/option-clicking on any field or variable name in a procedure (or anywhere such a name occurs, as discussed above in Chapter 1). The Field menu contains the name of the field, the field value, and a series of menu items you can apply to the field.

### Field Item (First Menu Item)

Selecting the first item on the popup menu (the Field item) opens the field value window. You can edit or monitor the value of the field. Omnis updates the value in the window whenever you bring the window containing the procedure to the top, but you can't observe the value change dynamically through this window.

The **F popup menu** on the value window is the same as the Field popup menu with the addition of the **Redraw** menu item. If you edit the field value, Omnis copies the value to the CRB when the window ceases to be the top.

### Field Value (Second Menu Item)

The second item on the Field menu is the field value.

### Field or Variable Type (Third Menu Item)

The third item is the kind of field or variable, such as Hash variables, Local variable, Format variable, and so on. Selecting this option opens the Values list window, which displays all the variables of that type and their values. See *Developing Client/Server Applications in Omnis* for more information about the Values list.

### Field Data Type (Fourth Menu Item)

The fourth item shows the field data type.

### Store Min And Max

The **Store Min And Max** item on the Field menu adds the minimum and maximum field values to the end of the menu. Omnis monitors the field and accumulates the minimum and maximum as your program proceeds. Once you have executed a line that assigns a value to the field, the minimum and maximum value items appear on the menu, along with the **Clear min and max** item that lets you turn off the feature. The **F popup menu** on the value window also displays the minimum and maximum.

If you choose either menu item, Omnis writes a line to the trace log. Fields that Omnis monitors for minimum and maximum values appear marked with "M" in values lists.

> **Note:** Turning on the **Store Min And Max** item slows down the debugger a good deal.

---

See the discussion of Breakpoints below for information about the other entries on the Field menu.