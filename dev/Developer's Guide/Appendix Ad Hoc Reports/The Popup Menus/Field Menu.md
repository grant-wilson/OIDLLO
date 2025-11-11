# The Popup Menus

This section reiterates much of what has gone before, but takes each popup menu in turn and briefly describes each option. You may have to refer back to a previous section for a fuller discussion of a particular topic.

## Field Menu

All the options that start with an Add, will add the following item to the end of the current Field list unless you have clicked in between two lines and created an insertion point.

### Add Fields

Opens the Add Fields dialog in which you can select fields and files for inclusion in the report. If you have defined any calculations, these can also be added to the list from the dialog.

### Add Calculation

Opens the Add Calculation dialog in which you can create calculated fields for inclusion in the report.

### Add AND

Places a Boolean AND operator at the current insertion point or at the end of the list if no insertion point is selected.

### Add OR

Places a Boolean OR operator at the current insertion point or at the end of the list if no insertion point is selected.

### Add Comment

Allows you to include a text comment line in the Field list. A description of what you use that query for could be added to the first line, for example.

### Alter Name

Having set up an initial Field list, you use this option to replace a selected field in the list by another field name.

### Invisible

Invisible fields can be included in the Field list for the purposes of the query, but they are omitted from the output. If a calculation is based on a field that you do not want printed out, you may include that field and make it invisible.

### Totaled

Includes the currently selected field in the totals section for the report. Must be selected if subtotals for a field are required.

### Format

Opens the hierarchical menu of field formatting options.

Selecting a format code for a field in the list will cause the field to be reformatted before being displayed. The standard options Left, Right, and Center allow the justification of the field to be specified. In addition, a selection of useful numeric and date format codes is provided. The codes correspond to those used with the `jst()` function and are displayed next to the fields in the list if the Options and Titles view is selected.