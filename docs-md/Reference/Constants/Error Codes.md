Error Codes

Errors set the values of #ERRCODE and #ERRTEXT. Warnings produce error codes between 1 and 99,999,
while fatal errors are greater than 100,000:
kerrCantlock
kerrDuplock
kerrUnqindex
kerrNonull
kerrBadlibrary
kerrBaddata
kerrCantopen
kerrCantcreate
kerrNoaccess
kerrCantshare
kerrWriteprot
kerrDiskfull
kerrCantdelete
kerrPortinuse
kerrPortdriver
kerrBadnotation
kerrBadproctext
kerrSQL

failure to set a multi-user semaphore
attempt to lock a record already locked by the same user
attempt to insert or update a record with non-unique value for unique index
attempt to insert or update a record with null value in field with nulls not allowed
attempting to open an invalid library
attempting to open an invalid data file
unable to open a file
unable to create a file
access to a file which is not available
a file in use elsewhere which cannot be shared
a write protected file or volume
a disk is full
a file which is locked or in use and cannot be deleted
attempting to open a port which is already being used
unable to open the driver for a port
error when attempting to evaluate unresolved notation
error when attempting to assign text to a procedure
error at server during execution of SQL command

