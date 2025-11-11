# Working with Data

The application would then retrieve the data, for example, into a list with the following procedure:

```omnis
Format variable FLIST (List)
Set current list FLIST
Define list (F_AgentView)
Perform SQL { SELECT selectnames(F_AgentView) FROM AgentView }
Build list from select table
```

You can then use the data in `FLIST` in your application, displaying it in a table field, for example.

## Sending SQL to the Server

The client application builds a SQL statement and sends it to the server. Omnis provides two different methods of doing this: the `Perform SQL` command and SQL scripts.

### Perform SQL

The `Perform SQL` command sends a single-line SQL statement to the current SQL session:

```omnis
Perform SQL { SELECT name FROM Agent }
OK message { Flag is [#F] }
```

Omnis sends to the server whatever you pass as a parameter to the command. It can be standard SQL or any other command statement the server can understand.