Set read/write files

Platform:
Parameters:
Syntax:

All

Reversible:

YES

Flag affected:

YES

File or list of files

Set read/write files {file1[,file2]...}

This command sets the file mode of the specified file(s) to read/write. The read/write file mode is the default
type of Omnis file; data can be both read from and saved to a read/write file. The other three file modes are
read-only, closed and memory-only. If a file is changed to read/write mode when in Prepare for update, the
data for the file format is re-read from disk. In multi-user systems, read/write files are locked when a
Prepare for... command is executed.

The file mode will revert to its former state if the command is used in a reversible command block.

In the procedure editor, a list of files is displayed. You can Ctrl/Cmnd-click on the file names to select
multiple names.

See the following example.

19. New invoice
---------------
Set read-only files {FINVNUMBER}
Prepare for insert
Enter data
If flag true

Set read/write files {FINVNUMBER}
; waits for and locks FINVNUMBER file
Calculate INVNO as CINVNUM+1
Calculate CINVNUM as INVNO
; Update both Invoice and constant file
Update files

End If
Redraw windows

See Do not wait for semaphores.

Set read-only files

Platform:
Parameters:
Syntax:

All

Reversible:

YES

Flag affected:

YES

File or list of files (F1, F2,..,Fn)

Set read-only files {file1[,file2]...}

This command sets the file mode of the specified file(s) to read-only. A read-only file can be read but not
written to. If Set read-only files is used as part of a reversible block, the file reverts to its original mode
when the procedure containing the command block terminates. The command does not cancel the Prepare
for update mode.

In multi-user systems, this command is used to prevent Omnis from locking certain files. When the files are
made read/write, they are locked and re-read. In multi-user systems, records such as invoice numbers and
totals, accessed by a number of users, should be made read-only to prevent delays caused by record locking.
The file must be returned to read/write status momentarily while it is updated.

In the procedure editor, a list of files is displayed. You can Ctrl/Cmnd-click on the file names to select
multiple names.
Set read-only files {FCONSTANTS,FSUPPLIERS}
Set main file {FORDERS}
Prepare for insert
Enter data
Update files if flag set

