# Keys

A key is a set of one or more columns that, taken together, uniquely identify a single row of data. That is, if you know the value or values for the key columns, you can find a single row with values that match those values.

A table can have more than one key; these are known as **candidate keys**. You pick one candidate key to use as the **primary key**. ANSI SQL lets you specify these constraints using `PRIMARY KEY` and `UNIQUE` clauses in the `CREATE TABLE` statement. See your database language manuals or SQL books for more information about this.

## Example: Agents Table

For example, the Agents table has a simple key: the `ID` of the agent.

**Agents**

| ID* | name | addr1 | addr2 | town | country | tel | fax | tour_type |
|-----|------|-------|-------|------|---------|-----|-----|-----------|

# Relationships

A database has more than one table in it, and using SQL you can relate one table to another by matching data values in the two tables. In designing a database, you create the columns in tables to represent the relationships between rows in such a way as to allow you to join the tables using SQL. A relationship is a mapping between data in two tables.

## Types of Relationships

You can have three types of relationship:

- **One-to-one**: each row corresponds to at most one row in the other table
- **One-to-many**: each row in one table corresponds to zero or more rows in the other table
- **Many-to-many**: each row in each table corresponds to zero or more rows in the other tables

# Foreign Keys

A **foreign key** is one or more columns in a table that map to the primary key in another table (the primary table). Using the data in the foreign key, you can relate the rows of the related table to the primary table.

## One-to-One Relationships

For one-to-one relationships, the foreign key is also a candidate key of the related table. For example, if there was a table `Agents_of_the_Year` that represented just those Agents who had won an award, the `ID` of the agent of the year is also the `ID` of the agent, and each `ID` is a candidate key of its table.

## One-to-Many Relationships

For one-to-many relationships, the foreign key is not a key in the related table, since there may be more than one row relating to the row in the primary table. For example, agents organize several tours, creating a one-to-many relationship between the `Agents` table and the `Tours` table. The `Tours` table contains the `Agent_ID` column, which maps to the `Agents` `ID` column. `ID` is the key of `Agents`, but `Agent_ID` is not a candidate key for `Tours`.