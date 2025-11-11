# Selecting Data from the Server into a File Based on Omnis Data

There is a bit more to data management in a client/server application, because no single application stands alone. Most applications will be part of a suite of applications that access the data from different perspectives. The suite shares views of the underlying conceptual schema—the overall view of the server database—and must follow the rules imposed by that schema. Any given application sees only its user view of the database; but all must ensure that the other applications can use the data.

Given this scenario, there are several problems you must deal with as an application developer:

- Views of multiple tables can't be updated
- Server DBMSs have differing referential integrity checking features
- Applications must often validate data and enforce business rules

## Updating Views

Certain kinds of views of a relational database cannot be updated. For example, if you construct an application view out of two or more tables by joining data into a single view, or if you view a table to which you have only read access, or if you view data by aggregating it through a `GROUP BY` clause, you cannot update the application view and have the updates put into the database.

When you join two tables together, the degree of the relationship (one-to-one, one-to-many, or many-to-many) determines what happens to the data from the two tables. In the case of a to-many relationship, one table must duplicate its data for each matching row in the other table. This is an extremely powerful feature of relational databases; but if all you see is this view and not the underlying tables, you cannot change the data.