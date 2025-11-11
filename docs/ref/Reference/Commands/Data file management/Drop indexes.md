# Drop indexes

Deletes all indexes for a specified file except the record sequence number index, allowing intensive operations like data import to proceed without index update overhead.

**Platform:** All

**Parameters:** File format name

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Drop indexes {file-name}
```

## Description

This command deletes all the indexes for the specified file apart from the record sequence number index. This enables intensive operations such as data import to proceed without the overhead of updating all the indexes. The `Build indexes` command can be used to rebuild the indexes which were dropped.

If the specified file name does not include a data file name as part of the notation, the default data file for that file is assumed. If the file is closed or memory-only, the command does not execute and returns with the flag false.

If you are running on a sharable volume, Omnis automatically tests that only one user is logged onto the data file (the command fails with the flag false if this is not true) and further users are prevented from logging onto the data until the command completes.

If a working message with a count is open while the command is executing, the count will be incremented at regular intervals. The command may take a long time to execute, and it is not possible to cancel execution even if a working message with cancel box is open.

The command sets the flag if it completes successfully and clears the flag otherwise. The command fails if there is more than one user logged onto the data file. The command is not reversible.

## Example

```omnis
; Fast import via a window
Do not flush data
Drop indexes MFILE
Open window WIMPORT
Call procedure {Do import}
Close window WIMPORT
```

## See also

Build indexes