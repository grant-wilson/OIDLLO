# Memory-Only Files

Creates a variable in the CRB with the file format structure. See Omnis Programming—Data Structures for details on using this variable.

# Closed Files

Denies access to the file; not used in client/server applications.

# Client Data Mapping

You can encounter many situations in an Omnis application where you need to do more than a simple building of a list. This section describes some of the alternatives for mapping client data to server data. The following sections detail the Omnis cursor commands that give you more control over fetching data from the server.

There are two parts to client/server data mapping: mapping client data into SQL and mapping SQL data into client data structures, as discussed above. Omnis gives you several alternatives for both.

## Mapping Client Data into SQL

There are several ways to map Omnis data into SQL statements.

### Square Bracket Notation

SQL statements can contain square bracket notation, which the section on expressions describes in more detail. When you construct a SQL statement, Omnis evaluates the expression and inserts the result as text into the SQL statement. If you use square bracket notation, you must faithfully supply quoted literals according to the rules imposed by the version of SQL you are using. So, for example, to update the Agent