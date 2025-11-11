# Check data

Checks the integrity of data files and optionally performs repairs on corrupted data structures.

**Platform:** All

**Parameters:**
- Perform repairs
- Check data file structure
- Check records
- Check indexes
- File or list of file names

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Check data [([Perform repairs][,Check data file structure][,Check records][,Check indexes])] [{file1[,file2]...}]
```

## Description

This command checks the data for the specified file or list of files, and works only when one user is logged onto the data file. If no file or list of files is specified, all the files with slots in the current data file are checked. If the specified file name does not include a data file name as part of the notation, the default data file for that file is assumed. If the file is closed or memory-only, the command does not execute and returns with the flag false.

There are `Check data file structure`, `Check records`, and `Check indexes` checkbox options. If none of these options is specified, the command does nothing; if only `Check data file structure` is specified, the list of files is ignored. If the `Perform repairs` option is specified, any repairs required are automatically carried out, otherwise the results of the check are added to the check data log. The check data log is not opened by this command, but is updated if it is already open.

If you are not running in single user mode, this command automatically checks that only one user is using the data file (the command fails with the flag false if this is not true), and further users are prevented from logging onto the data until the command completes.

If a working message with a count is open while the command is executing, the count will be incremented at regular intervals. The command may take a long time to execute, and it is not possible to cancel execution even if a working message with cancel box is open.

The command sets the flag if it completes successfully and clears the flag otherwise.

## Examples

```omnis
Check data (Check records) {MYDATA.ACCOUNT}
If flag true
    Yes/No message {View log}
    If flag true
        Open check data log
    End If
Else
    OK message {The check data file command could not be carried out, please make sure that only one user is logged onto the data file}
End If
```