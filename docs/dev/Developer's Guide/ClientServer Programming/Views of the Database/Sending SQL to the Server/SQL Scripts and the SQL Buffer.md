# SQL Text Substitution

You can substitute text into the SQL statement using square bracket notation, described in more detail in the section on expressions in Chapter 7. For example, the command:

```omnis
Perform SQL { SELECT name from [TABLENAME] }
```

where `TABLENAME` is an Omnis variable, substitutes the value of that variable into the SQL statement to use as a table name.

## SQL Scripts and the SQL Buffer

For longer statements that you may want to enter on more than one line, Omnis provides the SQL script. Omnis has a SQL buffer, an area of memory that contains a single SQL statement that you build up with a series of commands. The command `Begin SQL script` clears this buffer; the command `End SQL script` closes the buffer; the command `Execute SQL script` sends the contents of the buffer to the server. The `SQL:` command enters a line of SQL text into the buffer and appends a space to the end of each line. For example:

```omnis
Begin SQL script
SQL: INSERT INTO Agent
SQL: (name,number)
SQL: VALUES ('FRED',123)
End SQL script
Execute SQL script
```

is equivalent to the `Perform SQL` command:

```omnis
Perform SQL { INSERT INTO Agent (name, number) VALUES ('FRED', 123) }
```

**Note:** You cannot split a string literal over more than one line. You can however put more than one statement on a single line, separated by semicolons.

**Warning:** Omnis limits the size of the SQL buffer to 32K bytes. You should not try to build a SQL statement or series of SQL statements that exceeds this. In particular, do not use the square bracket notation to substitute in very large literal values such as blobs; you can easily exceed the 32K limit.

**Note:** The `End SQL script` command does nothing and is optional.

### SQL Buffer Processing

The SQL statement buffer holds all SQL statements entered but not yet executed since the last `Begin SQL script` or `Reset cursor` command. As Omnis processes each line and adds it to the buffer, you should understand how Omnis evaluates the functions and square brackets. Take, for example:

```omnis
INSERT INTO Agent insertnames([FIELD])
```

where `FIELD` contains the file format name "Agent". Omnis processes the command in a fixed sequence.

First, Omnis evaluates the square brackets. The INSERT statement now becomes:

```omnis
INSERT INTO Agent insertnames(Agent)
```

Next, Omnis evaluates the Omnis functions. It then places the expanded statement into the SQL buffer:

```omnis
INSERT INTO Agent  (name, telephone) VALUES (@[name], @[telephone] )
```

This is the standard bind variable notation that tells Omnis to bind the values in the named fields into the INSERT statement when you `Execute SQL script`. Whatever is in these variables when you execute the SQL statement (not when you create it) goes to the server. See the section on Bind Variables for details.

Finally, the commands `Begin SQL script` and `Reset cursor` all empty the SQL buffer for the current session.

### Managing the SQL Buffer

You can also use the commands `Get SQL script { field name }` and `Set SQL script { field name }` to copy the contents of the SQL buffer for the current session into a field or variable or to copy the contents of a field or variable into the current SQL buffer, respectively.

For example, to manipulate the contents of the SQL buffer directly, the following script displays the buffer and lets you change it:

```omnis
Get SQL script { #S1 }
Open value window #S1
Break point
Set SQL script { #S1 }
```

This uses the features of the Omnis debugger (see Debugging the Application) to display the SQL string in an editable window. You can then change the string and continue (Go) to put the changed string back into the buffer.