Perform SQL

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

SQL script
Perform SQL {sql-script}

This command sends a SQL statement direct to the current session without loading the SQL buffer. It
replaces the sequence
Begin SQL script
SQL: <sql-script>
End SQL script
Execute SQL script

The flag is set if the server accepts the SQL statement, otherwise the functions sys(131) and sys(132) can be
used to report the error returned from the server, for example
Set current session {Session_Ora}
Reset cursor(s) (Current)
Perform SQL {Select Name from Clients where Name like J%}
If flag false

OK message {Error returned: [sys(132)]}

End If

