# Set read-only files

Sets the file mode of specified files to read-only, preventing write operations while allowing read access.

**Platform:** All

**Parameters:** File or list of files (F1, F2,..,Fn)

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Set read-only files {file1[,file2]...}
```

## Description

This command sets the file mode of the specified file(s) to read-only. A read-only file can be read but not written to. If `Set read-only files` is used as part of a reversible block, the file reverts to its original mode when the procedure containing the command block terminates. The command does not cancel the Prepare for update mode.

In multi-user systems, this command is used to prevent Omnis from locking certain files. When the files are made read/write, they are locked and re-read. In multi-user systems, records such as invoice numbers and totals, accessed by a number of users, should be made read-only to prevent delays caused by record locking. The file must be returned to read/write status momentarily while it is updated.

In the procedure editor, a list of files is displayed. You can Ctrl/Cmnd-click on the file names to select multiple names.

## Examples

```omnis
Set read-only files {FCONSTANTS,FSUPPLIERS}
Set main file {FORDERS}
Prepare for insert
Enter data
Update files if flag set
```

---

# Set memory-only files

Sets the file mode of specified files to memory-only, allowing their fields to be used as global variables.

**Platform:** All

**Parameters:** File or list of files

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Set memory-only files {file1[,file2]...}
```

## Description

This command sets the file mode of the specified file(s), other than a main file, to memory-only. The fields from a memory-only file can be used as global variables. If you run out of character hash variables (for example, `#S1`, `#S2`), you can use memory-only files as follows:

1. Create a file format with some fields of the required type (Character, Numeric, and so on).
2. Designate the file format as a memory-only file.
3. Use the fields in your procedures as temporary storage for data.

When a memory-only file is changed to read/write, its fields are not cleared from the current record buffer. Similarly, when a file is changed from read/write to memory-only, its records are not cleared. Unlike hash variables, memory-only fields are initialized as empty when the library is launched.

If used in a reversible command block, `Set memory-only files` is reversed when the procedure containing the block finishes. This command does not clear the Prepare for update mode.

In the procedure editor, a list of files is displayed. You can Ctrl/Cmnd-click on the file names to select multiple names.