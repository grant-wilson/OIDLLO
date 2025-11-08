Client/server

createnames()
insertnames()
selectnames()
server()
updatenames()
wherenames()
You use the client/server functions (except server()) in SQL statements. These functions take a field name
list as an argument. Each evaluates to a string of text which is inserted automatically into the SQL buffer.
These functions allow you to write general purpose procedures that will work with any server and save
typing long SQL statements. They are of greatest benefit when you have Omnis file formats that map
directly to tables on the server.

The server() function returns information about the server.

Field name list
The general format of the field name list is to combine file and field names:
createnames(File1,File2,field1,field3)

You use various formatting devices to specify a range of fields or to include or exclude file or field names.
For example, to create a sequence of fields in the same file,

(field1..field3)

For field4 and all the following fields in the same file,
(field4..)

For all the fields in a file,
(filename)

You can remove particular fields from the values clause by inserting a minus sign before the field name. For
example, to remove the sequence field FSEQ from the clause,
(File1,-FSEQ)

