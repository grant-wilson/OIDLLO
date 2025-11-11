# SQL Variable Notation

When setting a table by setting the name to a string from a variable called `FIELD`, you must quote the square bracket notation expression:

```omnis
Perform SQL { UPDATE Agent SET name ='[FIELD]' }
```

> **Note:** You cannot use the string `'[][]'` (two sets of empty square braces) in your SQL statements because the DAMs use this string to mark the variables passed as `@[]`.

## Bind Variables

A bind variable is an Omnis variable to which you want to refer in a SQL statement. Instead of expanding the expression, Omnis binds (associates) the variable value with a SQL variable, which avoids some of the problems with using square bracket notation. 

If you place an `@` before the opening square bracket, then Omnis evaluates the expression and passes the value to the server directly rather than substituting it into the SQL statement as text. You can also use this syntax to bind large fields such as pictures into a SQL statement:

```omnis
Perform SQL { INSERT INTO Agent (agentPortrait) values (@[P_FIELD]) }
```

> **Important:** Do not quote bind variables, and use them only to represent complete literals or values. Otherwise, you will get an error from the server.