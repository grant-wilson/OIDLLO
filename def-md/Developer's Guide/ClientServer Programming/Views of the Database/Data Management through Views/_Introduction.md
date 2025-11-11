Working message { Accessing Vax... Please wait }

Call procedure 8 { Hello Vax }

Set client import file name { XprImportFile }

Open client import file

Begin SQL script  ;; DAL commands

SQL: SELECT cust_name, cust_city, credit_line FROM customer;

End SQL script

Execute SQL script

Retrieve rows to file

Close client import file

Data Management through Views

Using the Omnis facilities discussed in the last few sections, you can
q Create a conceptual schema
q Implement it on a server
q Insert, update, and delete rows on the server
q Select data from the server into Omnis based on Omnis data

