Porting Omnis Applications to SQL

If you are converting Omnis applications that use direct data file access to use SQL instead, you need to
convert the Omnis connections and you need to write additional procedures to handle data access.

Server Access

Omnis connections require special care when you move data from Omnis to the server.  The following notes
apply unless you have used forced relational joins in your Omnis application.
q The parent file sequence number becomes the primary key in the server table
q You must have a sequence field as part of the parent file
q When you transfer the corresponding parent records, the sequence numbers become the primary key

values

q When you move the child records to the server, you must create a foreign key as part of the child table,

into which you write the sequence numbers of the connected parent records

q Once you have loaded the records into the server tables, the server maintains referential integrity by the

server provided that you set up the keys accordingly

q If you have to move the data back into an Omnis data file, you should change the sequence field into a

number field, so that you can make a faithful copy of the primary key values held on the server

