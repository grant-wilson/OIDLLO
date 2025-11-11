# Reorganize data

Reorganizes the data structures in an Omnis data file to align with the current file format definitions.

**Platform:** All

**Parameters:**
- `Test only` - Tests whether reorganization is needed without performing it
- `Optimize` - Distributes free space to improve data storage efficiency
- `Convert pictures` - Converts all pictures in the data to a shared format
- `File or list of files` - Specific file(s) to reorganize (optional)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Reorganize data [([Test only][,Optimize][,Convert pictures])] [{file1[,file2]...}]
```

## Description

This command reorganizes the data for the specified file or list of files. Reorganization brings the data structures held in the Omnis data file into line with the file format definitions. The command is equivalent to the option available in the Check data file window (displayed when Data File Tools is selected from the Utilities menu).

If no list of files is specified, all files with slots in the current data file are reorganized.

If a specified file name does not include a data file name as part of the notation, the default data file for that file is assumed. If the file is closed or memory-only, the command does not execute and returns with the flag set to false.

If you are not running in single user mode, Omnis automatically tests that only one user is logged onto the data file. The command fails with the flag set to false if multiple users are logged on, and additional users are prevented from logging onto the data until the command completes.

If a working message with a count is open while the command executes, the count will be incremented at regular intervals. The command may take a long time to execute, and it is not possible to cancel execution even if a working message with cancel box is open.

The command sets the flag to true if it completes successfully and clears the flag otherwise.

### Parameters

**Test only:** If this option is specified, no reorganization is actually carried out. The flag is set to true if at least one file needs reorganization.

**Optimize:** Specifies whether reorganize with optimize is to be carried out. This distributes the free space to make data storage more efficient.

**Convert pictures:** Causes all pictures in the data to be converted to a shared format.

## Examples

```omnis
Reorganize data (Test only)
If flag true
    Yes/No message {Reorganize now?}
    If flag true
        Reorganize data
    End If
Else
    OK message {No reorganization required}
End If
```