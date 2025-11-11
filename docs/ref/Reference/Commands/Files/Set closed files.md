# Set closed files

Sets the file mode of specified files to closed, preventing data from being read or changed.

**Platform:** All

**Parameters:** List of files

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Set closed files {file1[,file2]...}
```

This command sets the file mode of the specified file(s), other than a main file, to closed. Closing a file prevents any data from being read or changed in that file.

If an attempt to close the main file is made, an error occurs. If `Set closed files` is used in a reversible command block, the file mode is reset when the procedure terminates. `Set closed files` does not cancel the Prepare for update mode. In multi-user libraries, closing a file prevents Omnis from locking it.

Closing a parent file when editing a child has the effect of protecting the connections from child to parent from change and saves time when locating child records because the parent record is not loaded.

In the procedure editor, a list of files is displayed. You can Ctrl/Cmnd-click on the file names to select multiple names.

## Examples

```omnis
Set main file {FPORDERS}
Set closed files {FINVOICES,FINVITEMS}
Set memory-only files {FCONSTANTS,FNAMES}
Set read-only files {FREADFILES}
```