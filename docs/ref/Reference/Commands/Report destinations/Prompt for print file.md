# Prompt for print file

This command displays the Select print file dialog box, allowing the user to choose a file for print output. If the selected print file already exists, an additional dialog prompts the user to delete it. If the user cancels the operation, the flag is cleared and the print file is closed.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Prompt for print file
```

## Description

The `Prompt for print file` command opens a system dialog that allows users to select or specify a file destination for print output. The command sets the flag to true if a print file is successfully selected, or clears the flag if the user cancels the selection.

When used within a reversible command block, the print file is automatically closed when the procedure terminates, ensuring proper resource management.

## Example

```omnis
Prompt for print file
If flag true
    Send to file
    Set report name r_addresses
    Print report
End If
```