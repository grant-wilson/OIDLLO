# Rename data

Renames the data for a specified file in a data file so that the data will belong to a file with a different name (renames a slot). The specified file format is disconnected from the data, and an empty slot and indexes for that file will be created as soon as that file is accessed again.

**Platform:** All

**Parameters:**
- File format name
- New file slot name

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Rename data {file-name/new-slot-name}
```

## Description

This command renames the data for a specified file in a data file so that the data will belong to a file with a different name; that is, it renames a slot. The existing file format name and the new slot name are specified as parameters.

The specified file format is disconnected from the data, and an empty slot and indexes for that file will be created as soon as that file is accessed again.

If the specified file name does not include a data file name as part of the notation, the default data file for that file is assumed.

If the file is closed or memory-only, the command does not execute and returns with the flag false.

If you are not running in single user mode, Omnis automatically tests that only one user is logged onto the data file (the command fails with the flag false if this is not true), and further users are prevented from logging onto the data until the command completes.

This command sets the flag if it completes successfully and clears the flag otherwise.

## Examples

```omnis
Rename data {C_CONTACTS/C_ARCHIVE}
If flag true
   OK message {File archived}
Else
   OK message {Can't archive when more than one user is logged on}
End If
```