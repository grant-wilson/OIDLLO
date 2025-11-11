# Referential Integrity Implementation

Systems have not yet fully implemented these integrity features. You should either choose one that does or use other features of the DBMS to handle the problem.

## Trigger-Based Approach

One way DBMSs let you control referential integrity is the trigger. A trigger is a stored procedure that the DBMS executes when a certain event occurs, and the set of available events will usually include updating, inserting, and deleting a row. You code the necessary SQL to maintain the referential integrity between tables into triggers, store them in the database, then let the DBMS worry about maintaining referential integrity. This option is not portable between database managers.

## Stored Procedure Approach

Another way is the more general stored procedure. The code in the procedure looks the same, but it is incumbent upon you to trigger the procedure rather than the database manager. This alternative is less direct, but in the absence of referential integrity or triggers is still effective if you are rigorous about calling the procedures. This option is also not portable between database managers.

## Application-Level Implementation

Finally, in the absence of any of these database features, or in a desire for complete portability, you can code the referential integrity checking into your application. This is the worst choice, generally, because you must code the rules into all your applications. If you need to do this in Omnis, you should create a template library with the appropriate procedures to maintain the database and have individual application developers copy that code into each application. You still must be rigorous about calling the procedures after every insert, update, or delete.

# Validation and Business Rules

In addition to referential integrity, there are other rules about the data that your applications may need to enforce. For example:

- Data is of a certain type