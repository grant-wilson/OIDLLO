# Preferences

There are several menu items in the File menu that let you control the appearance of Omnis, including:

- **Page Setup**: printer options (the standard dialog for printing)
- **Omnis Preferences**: various elements of the Omnis user interface
- **Menus**: which of the various menus should appear

Using the hierarchical Omnis Preferences menu, you can set:

- Options
- Help options
- Font tables
- Display formats and input masks
- Colors
- Default window positions
- Toolbars

## Options

Choosing Options displays a dialog letting you set several system and library options.

### Automatic names window

A toggle switch that displays the Field names window whenever Omnis expects you to enter a field name (system option).

### Enclose exported text in quotes

A toggle switch that encloses tab-delimited or comma-delimited text in single quotes (library option).

### Shared picture format

A toggle switch that lets you store pictures for display on any operating system or optimizes the format for the current system.

> **Note:** As you open objects in design mode, you can convert window and report pictures; the process is irreversible.

### Mixed-case field names

A toggle switch that lets you create fields and variables using upper and lower case characters in the names with a maximum of 255 characters in each name: `FirstName`, `Town`, `Credit`, `Balance_To_Months_End`, for example, instead of the default in Omnis to use upper case only with no more than 15 characters (library option).

### Case-sensitive field names

Omnis enables this switch when you enable the `Mixed-case field names` switch. This switch lets you create fields and variables in the same format with names that differ only in the case of the characters: `FirstName`, `FIRSTNAME`, `firstname`, for example. Without this option, these field names would all refer to the same Omnis item (library option).

### Show window procedures

If you call procedures defined on one object from other objects, you can display all the formats from all the objects in the open library by enabling this toggle switch (library option).

> **Warning:** Enabling this option significantly slows down display of the format list.

### Prompt For Reorganize

This switch, while you are using Omnis data files, prompts you when you change an index, connection, or field type in the corresponding file format. You can either reorganize the data file immediately or later using the Utilities menu. If you disable the switch, Omnis automatically reorganizes the data file (system option).

### Translate input/output (Windows only)

If you need to exchange data with a device or library that does not use the ANSI character set, toggling this switch translates exported text to extended ASCII format and imported text to ANSI. This does not affect standard Windows drivers such as DDE and graphic printer drivers (system option).

### Unique field names

A toggle switch, on by default, that forces you to create file-format field names in upper case with no more than 15 characters, with each name unique in the library. If you toggle the switch off, you can create duplicate field names in different file format objects. You then identify the field by adding the file format name as a prefix: for example `FSUPPLIERS.TOWN` and `FCLIENT.TOWN` (library option).

### Case-sensitive file format names

A toggle switch that lets you use mixed case when you name file formats. You can thus create file formats with names that differ only in the case of the characters, such as `FileOne`, `FileONE`, and so on. Some SQL servers have a similar naming convention; this switch lets you make use of those servers (library option).

### Use screen coordinates

A toggle switch that tells Omnis to scale windows in this library to the current monitor size at runtime.

> **Note:** This option applies only to runtime windows, not design mode windows. You should design your windows on a monitor with the highest resolution on which you will deploy your application.

### Scale fonts

A toggle switch available when scaling windows that lets you scale fonts in the windows as well.