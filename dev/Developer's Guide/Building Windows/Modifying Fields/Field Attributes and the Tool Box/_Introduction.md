# Field Attributes and the Tool Box

## Resizing Windows

- Position the mouse on the border (Windows) or size box (Macintosh) of the window
- Click and drag the edge or corner until the window reaches the size you require

## Overview

When you insert a field with a tool or double-click on an existing field, the tool box for the field appears. The tool box is a window that lets you change the field type or set various attributes of the field.

The dropdown list on the left lists all the different field types. The dropdown list on the right lets you display a different set of attributes in the form. Each field has a different set of attributes. The tool bar along the top of the tool box displays various buttons and dropdown lists that control the field.

## Tool Box Buttons

- **Pin** - A push-pin that ensures the field attributes tool box remains open
- **Check** - Accepts current input for field attributes
- **Undo** - Reverses last action for field attributes
- **Procedure** - Activates procedure editor for the field
- **Delete** - Deletes the field

When you double-click on a field, the tool bar displays these buttons, a dropdown list of field types, and a dropdown list of attribute categories. The field types let you change the type of the field; the categories display different sets of attributes for the field.

## Field Types

There are several kinds of Omnis fields, each with a different set of attributes:

- **Entry field** - Field for entering data
- **Display field** - Read-only field for displaying data
- **Check box** - Toggle field for on-off choices
- **Radio button** - Toggle field for one out of several mutually exclusive choices
- **Pushbutton and button area** - Control field
- **List** - Multiple-line field with scroll bars
- **Table** - Multiple-line field with table and column headers
- **Popup list** - List that pops up from the field area to make a choice
- **Dropdown list** - List that drops down from the field area to make a choice
- **Combo box** - A dropdown list that also lets you type in a value directly into the field
- **Popup menu** - A menu that works as a popup list
- **Extended area** - A screen area under the control of an Omnis extension
- **Picture** - A screen area into which you can paste a graphic or OLE or DDE object

## Attribute Groups

There are five groups of attributes, some of which apply only to certain field types:

- **General Attributes** - Properties specific to the type of field
- **Movement Attributes** - Behavior of fields on movement (drag and drop, autotab, window resizing)
- **3D Attributes** - Three-dimensional style of field and any picture associated with field representation
- **Formatting Attributes** - Display formats
- **Input Masks** - Data entry formats

### Attribute Groups by Field Type

The following table shows the groups associated with the different field types. In general, all types have general and movement attributes, most fields that display boundaries have 3D attributes, and only fields that let you input or display text have formatting or input attributes.

| Field Type      | General | Movement | 3D | Input Masks | Formatting |
|-----------------|---------|----------|----|-------------|------------|
| Entry           | X       | X        | X  | X           | X          |
| Display         | X       | X        | X  |             | X          |
| Check Box       | X       | X        | X  |             |            |
| Radio Button    | X       | X        | X  |             |            |
| Pushbutton      | X       | X        | X  |             |            |
| Button Area     | X       | X        |    |             |            |
| List            | X       | X        |    |             |            |
| Popup Menu      | X       | X        | X  |             |            |
| Dropdown List   | X       | X        |    |             |            |
| Popup List      | X       | X        | X  |             |            |
| Combo Box       | X       | X        | X  |             | X          |
| Table           | X       | X        |    |             |            |
| Picture         | X       | X        | X  |             |            |
| Extended Area   | X       | X        |    |             |            |