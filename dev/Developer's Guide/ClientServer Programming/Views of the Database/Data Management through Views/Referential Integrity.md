# Database Views and Constraints

## Understanding Database Views

Data in the database cannot be modified or added to through certain views because the database does not know how to distribute the data between the tables.

Similarly, if your view of the data is an aggregate view (for example, a sum of a group of rows), and you again do not have access to the underlying table, you cannot change or add to that data in the database.

Finally, if the database administrator grants an application user only `SELECT` access on the underlying data, this prohibits updates, inserts, and deletes of the underlying data.

Your application needs to take all this into account. Although to the application, all this data looks like a normal relational database, the underlying conceptual database may be very different. As a developer, you must understand the difference if you are to understand what you can and cannot do in your application.

## Referential Integrity

Referential integrity guarantees that the database as a whole reflects a consistent set of data. When you create a relational database with many tables, you also create relationships between the tables by including key and foreign key columns in the tables. A key is a set of columns that uniquely identifies the rows of a table. A foreign key is a set of columns that refers to a key in another table, creating a relationship between the tables. See the discussion of keys in *Designing a Client/Server Omnis Application*. Referential integrity is a set of rules that guarantees that if you have a foreign key in one table, you have the corresponding row in the table it refers to.

ANSI SQL defines an optional set of language elements in the `CREATE TABLE` statement that lets you specify keys and foreign keys (see ANSI X3.135-1989, *Database Language—SQL with Integrity Enhancement*). If you do this, the SQL database manager will guarantee referential integrity. Many SQL