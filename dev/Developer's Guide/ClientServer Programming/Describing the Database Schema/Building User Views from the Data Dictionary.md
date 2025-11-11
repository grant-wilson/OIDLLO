# General Purpose Data Handling

This command allows you to write general purpose data handling procedures.

## Example Procedure

**Parameter:** `TABLE` (Character)

**Local variables:**
- `LV_KEY_LIST` (List)
- `LV_KEY_NAME` (Character 31)

```omnis
Set current list LV_KEY_LIST

Define list {LV_KEY_NAME}

Describe table (Indexes) {[TABLE]}

Build list from select table

Perform SQL {DELETE FROM Customers WHERE wherenames(^KEY_LIST)}
```

> **Note:** Indexes can have multiple columns.

## Building User Views from the Data Dictionary

Using the `Describe table (Columns)` command, you can get column information about any accessible table in a server database. Omnis can use this information to build file formats that correspond to the tables with the `Make file format from table` command. This can give you a basis for creating your user views; it can also let you develop dynamic user views based on the structure of a server database.

For example, you can:
1. Attach to the server
2. Get a list of accessible tables
3. Get a list of columns for each table
4. Build a file format for each table

Once you have the file format, you can then use it in further Omnis programming, including data retrieval from the database using a standard `Fetch next row` loop. You can even share the file format by sharing the library in which you store it.

### Building a File Format from a Table

To build a file format that corresponds to the Agent table, you would execute these commands:

```omnis
Describe table (Columns) {Agent}

Make file format from table {fAgent}
```

The first command builds a select table with the column information. The second command reads the current select table and builds a file format called `fAgent` from the column information.

### Building a File Format from a List

You can also build a file format from a list containing the column information in the structure shown above for the `Describe table (Columns)` command. Just use the caret list marker in front of the list name:

```omnis
Make file format from table {fAgent, ^AGENT_LIST}
```