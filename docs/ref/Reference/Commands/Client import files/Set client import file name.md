# Set client import file name

Defines the name of the import file into which you wish to store data returned from a SQL transaction. This command moves data from the server to a tab-delimited import file on the local disk.

**Platform:** All

**Parameters:** File format name

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Set client import file name {file-name}
```

## Description

This command defines the name of the import file into which you wish to store the data returned from a SQL transaction. It moves data from the server to a tab-delimited import file on the local disk. The only parameter is the name of the Omnis import file. 

It is important to remember that the import file name supplied here should match the one you have used in the Omnis procedures that import the data.

## Example

```omnis
Set client import file name {xprImportFile}
Open client import file
Begin SQL script
SQL: select cust_name, cust_city, credit_line
SQL: from customer;
End SQL script
Execute SQL script
Retrieve rows to file
Close client import file
```

## See also

- Open client import file