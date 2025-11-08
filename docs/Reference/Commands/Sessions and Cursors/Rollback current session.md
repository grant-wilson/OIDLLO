Rollback current session

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

None

Rollback current session

This command cancels all transactions for the current session. It causes any SQL transactions sent to the
server since the last commit to be rolled back. The Rollback current session command is usually used in
conjunction with Autocommit (Off), and allows finer control of transaction management than the default
Autocommit system. With Autocommit (On), the default action for a session is only to rollback all
unsuccessful statements after an unsuccessful Execute SQL script. A standard management strategy is:
Autocommit (Off)
Begin SQL script
; SQL transaction
End SQL script
Execute SQL script
If flag false

Rollback current session

Else

Commit current session

End If
; Commit current session and Rollback

; current session override Autocommit (On)

