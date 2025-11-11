# Relationships and Data File Connections

To relate records in one file format to those in another format, you can either use key fields in the standard way or you can use Omnis connections. Using SQL, you can easily join tables by mapping the fields to one another. When you use Omnis data files directly, the equivalent to the SQL `WHERE` clause is a search condition and the `Enable relational finds` command followed by `Build list from file (Use search)`.

```omnis
Set search as calculation {(F_AGENT.AgentID=F_BOOKING.AgentID) &
(F_BOOKING.Date>='5/1/94')}
Enable relational finds {F_BOOKING,F_AGENT}
Build list from file (Use search)
```

You can put special field types on windows and reports so that Omnis automatically locates related records as you manipulate data for the main file. In the example above, when you prototype the window, a field for `F_BOOKING.AgentID` should follow the field for `F_AGENT.AgentID` with the attributes Invisible, Auto Find, Calculated, and Local. Its Calculated value is set to `F_AGENT.AgentID`. Because the field is local, it is updated whenever the preceding field changes value, and Auto Find locates the related record.

## Omnis Connections

An Omnis connection uses record sequencing numbers (RSNs) to link parent and child files. This makes it possible to design a system that makes the best use of the available disk space and can improve performance. Defining a connection for a file adds an additional indexed field to that file and uses the indexed field to store the RSN of a record in the other file.

> **Note:** For each file format, you may define up to twelve connected files. It is possible to make the connection in both directions by connecting the parent file to the child file, but this is not recommended.

To create the link between a child record and its connected parent record, read the records into the CRB and save the child to disk.

Omnis edits or inserts connections only for the main file. Once you have saved the connection, Omnis automatically loads the connected parents to the main file each time a command such as `Next` or `Previous` locates a main file record.

> **Note:** Omnis does not automatically read in records from the parent of a parent file (the "grandparent file"). To achieve this, you can use the `Load connected records` command for the parent file.

## Enable Relational Finds with Connections

The `Enable relational finds` command lets you use connections other than from the main file when finding records, building reports, and so on. The command:

```omnis
Enable relational finds (Use connections) {F1,F2,F3}
```

takes the connections for all three files into account when selecting sets of records. So if `F2` is a connected file for `F1`, and `F3` is a connected file for `F2` (grandparent of `F1`), the following procedure builds a list using all three files:

```omnis
Enable relational finds (Use connections) {F1,F2,F3}
Build list from file (Use sort)
```