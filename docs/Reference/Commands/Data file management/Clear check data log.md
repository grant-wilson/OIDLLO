Clear check data log

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None
Clear check data log

This command clears the check data log. The check data log stores all the results of a check data operation.
To clear the log, there is no need for the log to be open.

Check data (Check records) {MYDATA.ACCOUNT}
If flag true

Yes/No message {View log}

If flag true

Open check data log
; After looking at the data log
Yes/No message {Clear the log?}
If flag true

Clear check data log

End If

End If

Else

OK message {The check data file command could not be carried
 out, ensure that only one user is logged onto the data file}

End If

