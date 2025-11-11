# Make window from file

Creates a window format automatically using a file format as the template.

**Platform:** All

**Parameters:**
- File format name
- Window format name (optional)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Make window from file {file-name[/new-window-name]}
```

This command creates a window automatically using a file format as the template. The parameter takes the name of the Omnis file format to be used as the template and the name of the window format to be created.

The command displays a dialog in which the layout of the new window can be chosen by the user. When the OK button is selected, the new window is created. If you omit the name of the window format from the command, the user can enter the name of the new window format in the dialog.

If the window format name given already exists, the format is overwritten. If the existing format is not a window, an error occurs.

If the library is shared, it is not possible to predict when the changed formats become available to other users on the network. The reason is that formats are held in memory where space permits.

If multiple libraries are used, the first parameter (that is, file name) can be qualified by the name of the library. In this case, the window format name must be stored in the same library.

## Examples

```omnis
Make window from file {F_CUSTOMERS/W_CUST}
```

Square bracket notation can be used in the parameter string:

```omnis
Calculate #S1 as 'F_CUSTOMERS'
Calculate #S2 as 'W_CUST'
Make window from file {[#S1]/[#S2]}
Open window [#S2]
```

Using library qualification:

```omnis
Make window from file {Library1.File1/MyWindow}
; MyWindow must be stored in Library1
```