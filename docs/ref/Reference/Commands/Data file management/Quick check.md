# Quick check

This command performs a quick check on the current data file by examining the status of the data file through reading only the internal tables where records of any inconsistencies are stored. These records indicate corruption caused by either hardware or software failure. No attempt is made to systematically check the entire data file for problems (the `Check data` command is used for this purpose).

**Platform:** All

**Parameters:** Perform repairs (optional)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Quick check [(Perform repairs)]
```

## Description

The command sets the flag if the command completes successfully and clears the flag otherwise. The command is not reversible.

If the `Perform repairs` option is specified, any repairs required are automatically carried out, otherwise the results of the check are added to the check data log. The check data log is not opened by this command but is updated if it is already open.

If the `Perform repairs` option is specified, the following applies:

- If you are not running in single user mode, Omnis automatically tests that only one user is logged onto the data file (the command fails with the flag false if this is not true), and further users are prevented from logging onto the data until the command completes.

- If a working message with a count is open while the command is executing, the count will be incremented at regular intervals. The command may take a long time to execute and it is not possible to cancel execution even if a working message with cancel box is open.

## Examples

```omnis
Quick check
Yes/No message {View the check data log}
If flag true
   Open check data log
End If
```