# File Preferences and Format Strings

The **File >> Omnis Preferences** menu allows you to view and modify the standard strings for different types of format strings and input masks. You can remove a given format by entering a blank format in place of it; the menu will display the blank. There is no way to remove blank lines from this list, because removing them would change the formats assigned to all the fields that reference them, which isn't what you want to do.

When Omnis puts data into a field controlled by formatting attributes, it displays the data according to the format string, regardless of the format in which a user entered the data. When a user enters data into a field controlled by an input mask, Omnis rejects any text that does not conform to the format you have specified as the input mask.

# Entry and Display Fields

Entry and display fields are the workhorse fields of Omnis that let a user enter and display data. These fields have an **Object Name**, which is the name of the object, and a **Data Field Name** corresponding to a file format field or variable. The data in the field appears in the CRB in the named field or variable. The main difference between the two types of field is that the display field is read-only whereas you can enter data into entry fields. You can programmatically change a display field into an entry field with the `Enable field` command.

## Field Attributes

These fields have several attributes:

### Invisible
The field is invisible to the user but available to procedures as a data value.

### Local
The field recalculates when the previous non-local field changes.

### Active
Specifies whether the user can enter the field. If you make the field inactive by unchecking this checkbox, the user cannot enter the field, cannot tab to it, or do anything else to it. This lets you completely disable the field except for mouse-enter and mouse-leave events if you have enabled mouse events.

### Enabled (All except entry and display fields)
Specifies whether the user can change the data in the field. If you make the field disabled by unchecking this checkbox, the user can enter the field, scroll, and so on but cannot change data, data size, or any other characteristic of the field. Also, the field doesn't accept events aside from certain events based on the field type such as mouseup and mousedown. You use this to protect the data in the field by making it read-only.

### Calculated (Display field only)
Computes the field value from the expression in the **Calculation** field.

### Unique index check
Applies to indexed fields in an Omnis data file. When you try to leave the field, Omnis checks that the value does not already exist in another record.

### Automatic find
Applies to indexed fields in an Omnis data file. When you try to leave the field, Omnis looks for a matching record from the indexed data file field you specify.

### Zero shown empty
In a number field, zero values show as blank.

### Upper case only
Translates all text to upper case letters.

### Negatives allowed
In a number field, you can enter negative values.

### Show nulls
Display "NULL" if a field value is undefined. If you tab out of the field with a NULL value displayed, Omnis does not execute the field procedure.