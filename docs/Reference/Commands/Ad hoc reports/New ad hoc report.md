# New ad hoc report

Creates an ad hoc report using a template from the report templates file.

**Platform:** All

**Parameters:**
- `template-name` - The exact format name of the template in the templates file
- `session-name` - Optional session name for remote database access

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
New ad hoc report {template-name[/session-name]}
```

This command creates an ad hoc report using one of the templates stored in the report templates file. The templates file is called `TEMPLATE.REP` on Windows or `Report Templates` on macOS. The specified template must match the exact format name in the templates file.

A session name must be specified if the report is to be used against a remote server. The command opens the ad hoc report design screen and installs the Report menu, which has an option that allows you to save the finished report.