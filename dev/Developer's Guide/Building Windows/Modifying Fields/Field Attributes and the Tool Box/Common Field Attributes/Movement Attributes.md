# Field Type Attributes

Each field type has a different set of general attributes, and some have specific attributes in other attribute groups. The following sections detail first the common set of attributes, then the specific attributes for each type of field. These sections also discuss specific prototyping issues that arise with each type of field. If an attribute resembles an attribute in a prior field type, that section refers to the prior section rather than duplicating the description.

## Common Field Attributes

Many of the field types have attributes in common. The following sections tell you how to use these common attributes, noting when specific types don't use an attribute.

### Movement Attributes

There are three groups of movement attributes:

- **Autotab length**: the length at which Omnis automatically tabs to the next input field; used only on entry fields and combo boxes

  > **Note:** Autotabbing only works for characters you actually type into the field, not for characters you paste in. This feature is a typing aid, not a constraint on the field size.

- **Drag and Drop**: attributes that control the drag-and-drop feature of the field

- **Floating Edges**: attributes that control changing field size with respect to changing window size

#### Autotab Length

A window contains a series of entry fields (and combo boxes) in a particular tabbing order (see below for changing tabbing order). The user presses the tab key to move from field to field. To increase data entry speed, Omnis also lets you specify a point in the field at which Omnis will automatically tab to the next entry field or combo box. When the user reaches this character in the field, either by typing or moving the cursor, Omnis generates a tab and the cursor moves into the next field.

> **Tip:** You usually turn on autotabbing for a fixed-length field such as social security number or postal code. Turning it on for other fields doesn't much improve data entry speed.

#### Drag and Drop

The Omnis drag-and-drop feature lets you select data, then drag it to a field and drop it into the field. The drag-and-drop attributes make this feature available for specific fields.

- **Drag mode**: turns on the drag-and-drop feature for this field with specific type of dragging
  - `No Dragging` turns off dragging for this field
  - `Drag Data` lets you drag the data in a field
  - `Drag Object` lets you drag the field itself
  - `Drag Duplicate` lets you drag a copy of the field

- **Accept drop**: specifies the type of field from which you can drag a value into this field; one choice is `All Field Types`, which lets you accept any kind of data

#### Floating Edges

A size or grow box on a window lets the user dynamically resize the window while running the application. What happens to the field when this happens depends on the Floating Edges attributes. You can also set these attributes through the **Arrange >> Floating Edges** menu.

- Right edge
- Left and right edges
- Bottom edge
- Top and bottom edges