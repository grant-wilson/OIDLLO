# Prompt for import file

This command prompts the end-user to select the name of the import file. The flag is set if the import file is successfully selected, otherwise a Cancel clears the flag, closes the current file and closes the dialog. The selected file is used in any subsequent `Import data` commands.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Prompt for import file
```

## Description

When executed, this command displays a file selection dialog to the end-user, allowing them to choose an import file. If the file is successfully selected, the flag is set to true, and the file becomes available for subsequent `Import data` commands. If the user cancels the selection, the flag is cleared, the current file is closed, and the dialog is closed.

If the command is used as part of a reversible command block, the import file is automatically closed when the procedure terminates.

## Example

```omnis
Open window W_IMPORT
Prompt for import file
Prepare for import from file {dBase}
While flag true
  Prepare for insert
  Import data
  Update files if flag set
End While
Close import file
```