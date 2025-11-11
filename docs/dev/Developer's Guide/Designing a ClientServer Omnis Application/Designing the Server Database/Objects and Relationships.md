# Objects and Relationships

The first step in database design is to understand the things and processes that you are modeling with your database. Write a complete description of each object and task and review it with the people that use the objects and do the tasks to make sure they agree on the descriptions. Then turn it into a database model by creating tables for each object and process and the relationships between these objects and processes. It may be in the course of doing this that you recognize inefficiencies in the process, a side benefit of database design.

## Understanding the Tours Database Model

The diagram represents the objects and relationships in the Tours database. The square boxes in the diagram represent objects; the diamonds represent relationships. The label "1" means a to-one relationship, the label "M" means a to-many relationship. 

In this diagram, one agent organizes many tours, each of which has many bookings of many customers. **Organize** is a one-to-many relationship, while **Bookings** is a many-to-many relationship (see below).

```
Agents ---1--- Organize ---M--- Tours ---M--- Bookings ---M--- Customers
```

## Tables Structure

A table consists of rows and columns. In the case of design, you are specifying the table name and the column names and data types. Rows come later when you actually create records.