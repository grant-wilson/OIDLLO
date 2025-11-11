# Flush data

This command reverses a `Do not flush data` command and reverts to the default mode where the changed data is immediately written to disk after each `Update files` or `Delete` command.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** YES

**Syntax:**
```omnis
Flush data
```

## Description

The command sets the flag if the state of the 'Do not flush data' mode is changed and is reversible, restoring the previous state of the 'Do not flush' flag when reversed. If the previous mode was 'Do not flush data', the `Flush data` command will cause any modified data which has not been written to disk to be written on the next `Update files` or `Delete`.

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