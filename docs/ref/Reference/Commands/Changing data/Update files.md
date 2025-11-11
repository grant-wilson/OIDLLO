# Update files

This command writes the records in the current record buffer to disk and cancels the Prepare for... mode. The command must be executed when Omnis is in a Prepare for update mode, otherwise an error occurs.

**Platform:** All

**Parameters:** 
- `Do not cancel pfu` (optional) - Prevents the command from canceling Prepare for update mode

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```
Update files [(Do not cancel pfu)]
```

## Detailed Description

If a warning error code `kerrUnqindex` or `kerrNonull` is returned during the execution of this command, the Prepare for update mode is not canceled. This means that it is possible to check for these errors and recover without losing the data the user has already typed in. In fact, if you issue a new `Prepare for...` command, then Omnis will reread records, and any data that is already in the CRB will be lost.

The `Do not cancel pfu` option prevents the command from canceling Prepare for update mode. Thus, more changes can be made to the data, the multi-user locks remain in place, and another `Update files` can be executed.

The `Update files` command causes the indexes in the files to be re-sorted. Thus, in multi-user mode, the files are locked while the `Update files` command is executing. You can control this file locking by running the `Do not wait for semaphores` command.

When the `Do not wait for semaphores` command is active, the `Update files` command returns flag false and does nothing if the file is locked.

## Examples

Basic usage with flag checking:

```omnis
Open window W_addresses
Prepare for edit
Enter data
If flag true
   Update files
Else
   OK message {Files not updated, data invalid}
End If
```

Using the `Do not cancel pfu` option to make multiple changes:

```omnis
Open window W_addresses
Prepare for edit
Enter data
If flag true
   Update files (Do not cancel pfu)
   Calculate FCODE as 'New code'
   OK message {Code changed}
   Update files
End If
```

Inserting an invoice with related invoice items, keeping the parent record locked:

```omnis
Set main file {FINVOICE}
Prepare for insert
Enter data
Update files (Do not cancel pfu)
Set main file {FITEMS}
Calculate #L as 1
Repeat
   Prepare for insert
   Load from list
   Update files (Do not cancel pfu)
   Calculate #L as #L+1
Until #L > #LN
Update files
```

Controlling file locking with semaphores:

```omnis
Wait for semaphores
Prepare for edit
Enter data
Do not wait for semaphores
If flag true
   Repeat
      Working message {Waiting for file locks}
      Update files
   Until flag true
End If
```

## See also

Edit, Insert, Load error handler and the error constants in chapter 5.