# Report Detail Types

## Table Row Section Properties

Row section foreground and background objects (`$tabhobjs` and `$tabhbobjs`), height (`$tabhheight`), and linestyle (`$tabhlinestyle`).

Finally, there are the sets of horizontal and vertical dividers for the table (`$horzdividers`, `$vertdividers`: see the Table Divider type section below).

### Open Table Detail

The open table detail type adds the exceptions group that contains a list of exceptions for the row details of the table. An exception is a setting for an individual detail attribute that is different for a particular row in the table. This lets you specify attributes for a single cell using a list item expression, then change the attribute for all rows without changing the row with the exception. The `clearexceptions` method clears the list of exceptions, returning the attributes to their standard settings for all rows. When you look at a table in an open window, you are looking at an open table detail.

## Report Detail

A report detail is similar to a window detail but has attributes specific to its function. There are two types of report details: display and report picture details, which have some specialized attributes. Most of the attributes shared between these two types correspond to various settings available in the General attributes section of the report field tool box.

### Common Report Detail Attributes

All report details share the following attributes:

- **Field name** (`$fieldname`): the name of the data field
- **Calculated** (`$calculated`): whether the detail value comes from a calculation expression or from the data field value directly
- **No line if empty** (`$nolineifempty`): whether the report suppresses the entire report line if this field is empty
- **Invisible** (`$visible`): whether to display the field
- **Font extra** (`$fontextra`): comes from the Extra spacing points option in the Movement attributes section

### Display Detail

A display detail is a detail in a report that displays a text or numeric data value in some format, much like a data entry field in a window. The display detail has attributes from four separate sections of the tool box:

- **Skip section if empty** (`$nosecifempty`): suppresses the whole section for an empty value
- **Auto find** (`$autofind`): connects to another data file
- **Duplicates blank** (`$dupblanks`): displays duplicate values as blanks across rows
- **Zero shown empty** (`$zeroempty`): displays 0 values as empty
- **Show nulls** (`$shownulls`): displays NULL for null values
- **Show like** (`$showcommas`, `$negbrackets`): formats numbers with commas or brackets
- **Floating** (`$floating`): whether the field floats
- **Horizontal sliding** (`$horzslide`): whether the field slides to the side when the neighboring field is empty
- **Horizontal extending** (`$horzextend`): whether the field extends to the side to accommodate longer data
- **Totaled** (`$totaled`, `$totalmode`): whether Omnis is to track the field totals and what kind of aggregation to do; setting `$totalmode` sets `$totaled` automatically to indicate totalling is happening

### Report Picture Detail

A report picture detail is a detail in a report that displays a picture, much like a window picture detail. The attributes are similar as well:

- **Do not scale** (`$noscale`)
- **Line offset** (`$lineoffset`)
- **The picture** (`$picture`)

Note, however, that report picture details differ from window picture details in the attributes they inherit from report detail, a completely separate attribute tree from window detail.