# Error Codes

Errors set the values of `#ERRCODE` and `#ERRTEXT`. Warnings produce error codes between 1 and 99,999, while fatal errors are greater than 100,000.

## Constants

- `kerrCantlock` â€” failure to set a multi-user semaphore
- `kerrDuplock` â€” attempt to lock a record already locked by the same user
- `kerrUnqindex` â€” attempt to insert or update a record with non-unique value for unique index
- `kerrNonull` â€” attempt to insert or update a record with null value in field with nulls not allowed
- `kerrBadlibrary` â€” attempting to open an invalid library
- `kerrBaddata` â€” attempting to open an invalid data file
- `kerrCantopen` â€” unable to open a file
- `kerrCantcreate` â€” unable to create a file
- `kerrNoaccess` â€” access to a file which is not available
- `kerrCantshare` â€” a file in use elsewhere which cannot be shared
- `kerrWriteprot` â€” a write protected file or volume
- `kerrDiskfull` â€” a disk is full
- `kerrCantdelete` â€” a file which is locked or in use and cannot be deleted
- `kerrPortinuse` â€” attempting to open a port which is already being used
- `kerrPortdriver` â€” unable to open the driver for a port
- `kerrBadnotation` â€” error when attempting to evaluate unresolved notation
- `kerrBadproctext` â€” error when attempting to assign text to a procedure
- `kerrSQL` â€” error at server during execution of SQL command