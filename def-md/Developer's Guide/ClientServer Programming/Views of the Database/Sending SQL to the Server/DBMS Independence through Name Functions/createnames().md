SQL: INSERT INTO FTEL insertnames(FTEL)

; which Omnis expands to the expression

INSERT FTel (ftname, ftnum) VALUES (@[FTNAME], @[FTNUM])

There are cases where you do not want to insert a value into certain columns, taking the default or NULL
instead.  You can eliminate some columns from the insert statement like this:

SQL: INSERT FTel insertnames(FTEL,-FTNUM)

updatenames()

The updatenames() function produces a SET clause suitable for inclusion in a SQL UPDATE statement:

SET NAME1=@[NAME1], NAME2=@[NAME2],....

Where you do not want to update certain columns, you can eliminate them from the update statement like
this:

SQL: Update FTEL updatenames(FTEL,-FTNUM)

; this sends Update FTEL SET FTNAME=@[FTNAME]

createnames()

The createnames() function produces a column specification clause suitable for inclusion in a SQL
CREATE TABLE statement of the form

NAME1 CHAR(10), NAME2 NUMBER(16,2), NAME3 VARCHAR(n),....

For example, this command creates a temporary table on SQL Server based on the file format AUTHORS:

SQL: CREATE TABLE Temp ( createnames (AUTHORS) )

The file format AUTHORS supplies the data definition for the table.  The advantage of using createnames()
over explicit SQL is that the DAM does the work of finding suitable server data types for you.  Your SQL in
Omnis will be the same for SQL Server, Oracle, SequeLink, and so on, although the actual CREATE
statements will vary with the servers.

Some servers default to NULL and other to NOT NULL.  To force the required column type, add /N for
NULL or /NN for NOT NULL to the appropriate file or field names.

(cid:83)(cid:32) If your server does not allow the NULL keyword for a particular data type, using /NN or

/N will produce an illegal SQL statement.  For example SQL Server does not allow
NULLs for BIT columns.

