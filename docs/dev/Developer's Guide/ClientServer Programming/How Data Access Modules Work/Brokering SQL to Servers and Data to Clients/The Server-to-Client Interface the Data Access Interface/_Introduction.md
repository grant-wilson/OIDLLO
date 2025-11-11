# SQL Integration and Data Access

## SQL Statement Binding

Omnis allows you to build SQL statements and bind parameters into the statement based on your program variables. The next section describes the other side of the interface. ESQL is another mechanism for making your code portable between data managers.

## Omnis and SQL Integration

Omnis, being a fourth-generation language like SQL, has a more natural integration with SQL. As the discussion below on SQL scripts will show you, you can easily build SQL statements and bind data from Omnis variables into them using a small number of Omnis commands. Because Omnis commands are independent of the underlying data manager, you don't need to make the choice between API and ESQL. The Omnis language provides the very straightforward, independent interface that ESQL provides for third-generation languages.

## The Role of Omnis DAM

The job of the Omnis DAM in this side of the interface is to convert the standard Omnis commands into SQL acceptable to the target data manager, as well as converting other Omnis commands into the underlying vendor or middleware APIs. Because not all vendor APIs and middleware support even the standard features of SQL, you need to be aware at all times of the limitations of the DAMs you intend to use. The sections below give you all the information you need to understand the differences between various DAMs in the client-to-server interface.

## The Server-to-Client Interface: The Data Access Interface

Having made the request to the server, what about the other side: getting a response back? There are two kinds of responses you need to get from a database manager once you've submitted a request:

- Data
- Status