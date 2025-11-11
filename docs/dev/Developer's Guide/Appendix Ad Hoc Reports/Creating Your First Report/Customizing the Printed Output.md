# SQL Query Syntax

```omnis
COLOR IN ('RED','BLUE','GREEN')
```

This is equivalent to the following Omnis query:

```omnis
COLOR = RED,=BLUE,=GREEN
```

The `Not in` query returns the inverse of the record set, returning all records that are not in the provided list of values.

## Changing Field Titles in Reports

To change the title of a field in the report:

1. Select the **Titles** pushbutton
2. Select the required line in the Field list
3. Enter the required text in the entry box at the top of the window

## Customizing the Printed Output

The **Customize** pushbutton displays the report layout used to create the Ad hoc report. This screen does not allow fields and sections to be added to the report layout. 

Deleting fields from this screen removes the display of the field values from the report output; however, the searches, calculations, sorting, and subtotals of the affected fields still appear. 

The role of this screen is to allow cosmetic changes to be made to the report output, such as:
- Adding your own graphics
- Changing fonts
- Moving fields

### Page Heading Section

The page heading section (printed once at the top of each page) contains text strings in which certain field values are embedded. For example, the first string might be