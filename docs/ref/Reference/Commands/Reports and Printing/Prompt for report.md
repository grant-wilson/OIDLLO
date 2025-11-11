# Prompt for report

This command prompts the end-user to select a report format. It displays a dialog box in which the report format is selected. The dialog also allows the user to modify the report parameters and sort fields.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Prompt for report
```

## Description

If more than one library is open, the reports visible to the current library (that is, reports in the current library plus those marked as external in other libraries) are listed.

Only one report format can be active at any one time. Omnis sets the flag if a report format is selected. If the dialog is closed without a selection made, the flag is cleared and the current report is unchanged.

The command can be used as part of a reversible command block, in which case the original report format name is restored when the procedure containing the block of reversible commands terminates.

## Examples

```omnis
Prompt for report
If flag true
   Print report
End If
```