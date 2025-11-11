# Data Field Properties

## Field Type Toggle

- **Data Field**: Toggles type of field from picture to data field
- **Picture Field**: Toggles type of field from data to picture field
- **Delete**: Deletes the field

The dropdown list lets you choose which group of attributes you want to see in the window: General, Formatting, Movement, or Totaling. If you press the Data Field button, you see all of these groups; if you press the Picture Field button, you see only the General and Movement groups, since formatting and totaling are irrelevant to picture fields.

## General Attributes

General attributes let you control the general behavior and appearance of the data or picture field.

### Data Field Name

The file format field name for the data to print.

**Note:** You can use the Field Names window to get a list of file format fields; type `F9`/`Cmnd-9` to see this window if it doesn't appear automatically.

### Calculated

Whether the field derives from a calculation or a file format field. If calculated, you can leave the Data Field Name empty unless you need the value elsewhere in the report, in which case you should put a hash variable to which to assign the value into the Data Field Name.

### Invisible

Whether to print the value or not. You use this to make the value available in calculations.

### No line if empty

If the field has no value, don't print the line. This lets you have variable-sized Record sections, useful especially for multiple-line sections such as address labels.

### Skip section if empty

If the field has no value, don't print the rest of the Record (or Positioning) section.

### Auto find

The field is a foreign key used to match to a separate data file. Not used in client/server reports.

### Duplicates blank

Suppresses printing of duplicate values within a sort field break, so that the report only shows a single value for several records instead of repeating the value.

### Zero shown empty

Displays zero values as blanks.

### Show nulls

Displays fields with no value using the text "NULL".

### Show like (123.4)

Displays negative numeric fields with parentheses instead of a minus sign ("-").