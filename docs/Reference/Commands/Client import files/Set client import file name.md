Set client import file name

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

File format name

Set client import file name {file-name}

This command defines the name of the import file into which you wish to store the data returned from a
SQL transaction. It moves data from the server to a tab-delimited import file on the local disk. The only
parameter is the name of the Omnis import file. It is important to remember that the import file name
supplied here should match the one you have used in the Omnis procedures that import the data.
Set client import file name {xprImportFile}
Open client import file
Begin SQL script
SQL: select cust_name, cust_city, credit_line
SQL: from customer;
End SQL script
Execute SQL script
Retrieve rows to file
Close client import file

See also Open client import file.

