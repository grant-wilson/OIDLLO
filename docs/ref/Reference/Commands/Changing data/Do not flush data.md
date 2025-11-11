# Do not flush data

This command causes all data file operations to be carried out without writing the changed data to disk at each `Update files` or `Delete` command. It is designed to speed up data file operations when the user is prepared to take extra risks of data loss.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Do not flush data
```

## Description

The command operates best when there is a single user logged into the data file. It is unlikely to cause a speed increase if the data is on a network volume (that is, shared by several users).

If the `Test for only one user` command is used at the beginning of the procedure, new users are prevented from opening the data file until the procedure terminates.

The command sets the flag if the state of the 'Do not flush data' mode is changed. When placed in a reversible block, the command restores the previous state of the 'Do not flush' flag upon the termination of the procedure.

## Examples

```omnis
; fast import via window
Test for only one user
If flag true
   Do not flush data
   Drop indexes
End If
Open window W_IMPORT
Prepare for import from file {dBase}
While flag true
   Prepare for insert
   Import data
   Update files if flag true
End While
Flush data now
; this tells Omnis to write the
; data immediately to disk
Rebuild indexes
Flush data
; Changes mode back to 'Flush data'
```

## See also

`Flush data`, `Flush data now`