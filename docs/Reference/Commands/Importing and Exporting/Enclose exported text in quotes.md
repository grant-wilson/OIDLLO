# Enclose exported text in quotes

This command ensures that exported text is enclosed in double quotation marks when sending report output to a file. Quoted literals will also be enclosed in double quotes, for example, "hello" becomes ""hello"", and 'hi' becomes "'hi'".

**Platform:** All

**Parameters:** Enable (optional)

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Enclose exported text in quotes [(Enable)]
```

## Description

The `Enclose exported text in quotes` command wraps all exported text fields in double quotation marks during report export operations. This is particularly useful when exporting data to delimited text files where text fields need to be clearly distinguished from numeric or other data types.

When enabled, the command applies quotation marks to all text content in the export. Any quotation marks already present in the source data will be doubled to maintain proper escaping. For example, the text "hello" becomes ""hello"", and 'hi' becomes "'hi'".

This command must be used in conjunction with `Send to file` and typically before the `Print report` command to affect the exported output.

## Example

```omnis
Set report name R_EXPORT1
Send to file
Prompt for print file
Enclose exported text in quotes
Print report
```