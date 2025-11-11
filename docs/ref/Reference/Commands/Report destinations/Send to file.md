# Send to file

Directs report output to the currently selected print file as plain text with appropriate line terminators.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Send to file
```

## Description

This command directs the report output to the currently selected print file. The report is sent as a text file (no text style or formatting) with the appropriate line terminators. The print file is not closed when a report finishes, allowing you to print multiple reports without changing the destination or the name of the print file.

When you select the destination using the dialog window (see `Prompt for destination`), the Page size pushbutton allows you to set up the form feeds and lines per page. These settings are stored in the preferences file.

The `Set lines per page` command allows you to specify page length from procedures. If the Send form feed option is selected, then the end of each page is marked by a form feed character; otherwise, the pages are forced by sending multiple line feeds.

`Set print file name` is used to designate the file name.

## Example

```omnis
Send to file
Set lines per page {46}
Set print file name {Output.TXT}
Print report
```

## See also

`Set print file name`