Delete client import file

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

Client import file name

Delete client import file {file-name}

This command deletes the current import file that was named with the Set client import file name
command. It does not warn you if the file is open or if it doesn't exist, it just removes the file if possible.
You are responsible for deciding if the client import file name set previously is the correct one.
Set client import file name {xprImportFile}
Open client import file
Begin SQL script
SQL: select cust_name, cust_city, credit_line from customer;
End SQL script
Execute SQL script
Retrieve rows to file
Close client import file
Call procedure 77 {Send file via modem}
If flag true

Delete client import file {xprimportFile}

End If

