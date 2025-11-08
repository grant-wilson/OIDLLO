Get SQL script

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

Field name or variable
Get SQL script {field-name|variable}

This command loads the contents of the SQL buffer for the current session into a specified field or variable.
It provides direct access to the SQL statement buffer. The field name parameter can be any Omnis character
field or variable. The SQL buffer holds all SQL statements an text entered since the last Begin SQL script
which have not yet been executed. The square brackets and SQL functions will have been evaluated but the
values of indirect @[] square bracket notation will not be available.

The commands Begin SQL script, Execute SQL script, Perform SQL and Reset cursor(s) all empty the SQL
statement buffer for the current session. Therefore, using Get SQL script after Perform SQL will do nothing.
Begin SQL script
SQL: Insert into [TABLE] insertnames(FTABLE)
End SQL script
Get SQL script {#S1}
Yes/No message {Do you want to send '[#S1]'}
If flag true

Execute SQL script

Else

Reset cursor(s)

End If

