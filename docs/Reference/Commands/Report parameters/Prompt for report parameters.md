# Prompt for report parameters

Opens the Report parameters dialog for a specified report format, allowing users to configure margins, page settings, and export formats.

**Platform:** All

**Parameters:** Report format name

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Prompt for report parameters report-name
```

This command opens the Report parameters dialog for the specified report format. It works in the same way as the Parameters option in the Modify menu of the report designer. It allows the user to set up margins, page settings, and export formats for the current report.

```omnis
Yes/no message {Do you want to change the parameters for [sys(80)]?}
If flag true
   Prompt for report parameters [sys(80)]
End If
Call procedure 44 {Print}
```