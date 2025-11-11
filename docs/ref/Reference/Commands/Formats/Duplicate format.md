# Duplicate format

Duplicates an existing library format to create a new format with a specified name.

**Platform:** All

**Parameters:** Format name/New name

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Duplicate format {format-name/new-name}
```

This command creates a new library format by duplicating an existing one. The name for the new format is specified in addition to the format you want to duplicate. Errors, such as attempting to use a name that is already in use, simply clear the flag and display an error message.

Typical uses of this command are to allow users to make changes to reports and searches.

**Examples:**

```omnis
Duplicate format {S_Area/S_USER}
If flag true
    Modify format {S_USER}
    Set search name S_USER
    Print report (Use search)
End If
```