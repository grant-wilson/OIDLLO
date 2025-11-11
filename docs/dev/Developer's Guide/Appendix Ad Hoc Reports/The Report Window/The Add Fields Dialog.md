# Format Commands

Format commands are those used in the `jst()` function. To center a field and title it "Customer Code", the title\format entry is:

```omnis
Customer Code\^
```

A selection of useful formatting strings are provided in the Format option of the Field popup menu.

Placing a number after the slash sets the maximum number of characters to be displayed for that field, for example:

```omnis
Notes\15
```

This truncates the Notes field to 15 characters.

## The Add Fields Dialog

The Add Fields dialog is opened automatically when you create a new Ad hoc report.

You use it to select the files and the fields to be used in the report. To select a file, you can either double-click on the file name line, or select the line and use the appropriate Select/Deselect pushbutton. As you double-click on a file name in the top list, it is checked.

Having selected a particular file, you can now add fields to the Field list by either:
- Double-clicking on individual field names in the lower list
- Ctrl/Cmnd-clicking to select a group of fields and using the Add pushbuttons
- Clicking on the Select all fields button to select the complete set of fields

If you add fields to a report and then deselect the file to which they belong, their values in the report become constant: Omnis does not step through that file when the output table is built. Thus, if you want to remove a file's fields from a query, you must use the standard Cut option to delete the fields from the Field list and also deselect the file.