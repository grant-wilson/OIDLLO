# Change Display Formats

These menu items let you specify the input or display formats for the various Omnis data types:

- Date-Time
- Number
- Boolean
- Text

The section **Format Strings** gives details on the format strings. See **Windows Attributes** for more information on setting up the display format tables through the window attribute tool box.

## Input Masks and Display Formats

The **Change input masks** item lets you change the set of input masks, a character format that structures the data you can enter through a field. The other menu items (such as **Change number formats**) change the display formats, the structure with which Omnis displays the data in a field.

All these menu items bring up a dialog box that lists the current set of formats and lets you add, change, or delete from the list. The File format editor displays the date formats listed here, and the Field names window lists all the date format strings with examples of their displayed output.

## Assigning Formats

You assign these formats to individual fields in windows and reports using the attributes tool box. Omnis stores these format strings in the system tables specific to the design library. See **Character** for details on string formats.

### Important Considerations

If two library files use the same data file, both library files must contain the same display format strings. Otherwise, the same fields display differently in the two libraries, and date arithmetic and comparisons may work differently.

## Custom Formats

You can also associate custom formats with individual fields; see **Field Attributes** and the **Tool Box** for more information on the attributes tool box. You can replace the definitions in the system tables through the window attribute tool box, which makes them available to all windows in your library. See the section on **Window fields**.