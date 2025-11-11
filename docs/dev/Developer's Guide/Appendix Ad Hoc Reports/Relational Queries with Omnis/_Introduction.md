# Relational Queries with Omnis

The default multi-file report option is to use the Omnis connections to create automatic relational joins. Thus a report query involving two connected files `FPARENT` and `FCHILD` selects only those lines in which there is a connection between the records.

In SQL terms, the primary key is the parent file record sequence number, and this is copied to the connection field in the child file as the child record is inserted. Using this analogy, the table is generated using the pseudo SQL:

```omnis
SELECT * FROM Fparent, Fchild WHERE Fparent CONNECTED FOR FCHILD
```

or

```omnis
WHERE Fparent.SequenceNumber = Fchild.CONNECTION
```

When the Automatic Connections option is turned off, the "where files are connected" condition is ignored and you get a join of the two files' tables. So, in our `FPARENT`, `FCHILD` example, if there are three records in each file, the table is:

```
Parent1 Child1
Parent1 Child2
Parent1 Child3
Parent2 Child1
Parent2 Child2
Parent2 Child3
```