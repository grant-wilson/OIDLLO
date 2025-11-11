# General Message Variables

Omnis has a number of general message variables to keep track of such things as the workstation number `#MU`, the current user `#UL`, and so on. Others include `#F` which stores the status of the Flag, and `#NULL` stores a null value.

## #???

This is displayed by Omnis when a reference is made to a field which does not exist. This can occur when you delete a field name from a file format or when a window format is copied into your library that references non-existing fields (for example, the corresponding file format has not been copied). This is a "special variable" with zero length and hence it cannot hold data.

## #CT

Read-only numeric variable which stores the current tick count since the system was booted; the tick count is incremented 60 times per second.

## #F

Numeric variable which stores the status of the Flag (1=flag true or "set"; 0=flag false or "cleared"). The value of the flag can be tested using the `If...` commands.

## #MU

Read-only numeric variable which stores the current workstation number (`#MU=0` when Omnis is running in single-user mode). When in multi-user mode, Omnis automatically assigns a number to each workstation. The numbers are not necessarily contiguous and often jump in multiples of 255 depending on the serial numbers of the workstations currently logged on. For data files on PC hard disks which are non-sharable, `#MU` is set equal to 0. When a user quits using a data file, the `#MU` number is made available for a new user.

The `Test for only one user` command is used to check if anyone else is accessing a data file.

## #NULL

Returns a NULL value; it can be used to assign a null value to a field or variable. A null value is not the same as zero (for numeric and Boolean data types) or "empty" (for non-numeric or Boolean data types). When a field has a value of null, it is completely unknown as to what that value is, and there is therefore no way to operate on that field value.

## #UL

Read-only numeric variable which stores the current user level in the password security system. In a range 0 to 8, a value of 0 represents the master user level.