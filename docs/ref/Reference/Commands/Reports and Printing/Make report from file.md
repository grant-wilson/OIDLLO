# Make report from file

Creates a report format automatically using a file format as a template.

**Platform:** All

**Parameters:**
- File format name
- New report format name (optional)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Make report from file {file-name[/new-report-name]}
```

This command creates a report format automatically using a file format as a template. The parameter takes the name of the Omnis file format to be used as the template and the name of the report format to be created. 

Square bracket notation can be used in the parameter string:

```omnis
Calculate #S1 as 'F_CUSTOMERS'
Calculate #S2 as 'R_CUST'
Make report from file {[#S1]/[#S2]}
Set report name [#S2]
Print report
```

The command displays a window in which the layout of the report can be chosen and the style and titles can be set up by the user. When the OK button is selected, the report is created. If you omit the name of the report format from the command, the user can enter the name of the new report format in the same window.

If the given report format name already exists, the format is overwritten. If the existing format is not a report, an error occurs.

If the library is shared, it is not possible to predict when the changed formats become available to other users on the network. The reason is that formats are held in memory when space permits.

If multiple libraries are used, the first parameter (file name) can be qualified by the name of the library. In this case, the report format name must be stored in the same library:

```omnis
Make report from file {Library1.File1/FREPORT}
; FREPORT must be stored in Library1
```