# Test for a current record

This command tests for the presence of a current record from a specified file format.

**Platform:** All

**Parameters:** `file-name` (optional) - The file format to test. Defaults to the main file if not specified.

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Test for a current record [{file-name}]
```

## Description

This command tests for the presence of a current record from a specified file format. The flag is set if a current record for the file is found and cleared if not. The flag is also cleared if the selected file is a memory-only or a closed file. The test is carried out on the main file if no other file format is specified.

## Examples

```omnis
Test for a current record {FCLIENTS}
If flag false
    OK message {No client record, locating first}
    Find first
End If
Prepare for edit
Enter data
Update files if flag set
```