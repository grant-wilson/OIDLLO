End SQL script

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

End SQL script

This command defines the end of a block of SQL statements and text which are placed in the SQL buffer
before being sent with the Execute SQL script command. The marker for the start of the block is the Begin
SQL script command. When Autocommit is on, the statements between the Begin SQL script and End SQL
script commands are committed or rolled back automatically.

The Perform SQL command is an alternative to the Begin–End–Execute SQL script sequence, and allows
SQL statements to be executed while bypassing the SQL buffer.
Begin SQL script
Describe table (Columns)
Build list from select table
SQL: Insert table_name Col1, Col2 values
SQL: ([lst(1,Col1)], [lst(1,Col2)])
End SQL script
Execute SQL script
; If flag is returned true, no errors and the
; transaction is committed at the next Begin SQL script

