wherenames()

The wherenames() function is a shortcut for creating SELECT, UPDATE, or DELETE statements which
include constraining WHERE clauses.  The function builds a SQL expression in the WHERE clause using a
one-to-one correspondence between a variable name and a SQL column name.  Omnis expands

Perform SQL {SELECT * FROM Agent WHERE wherenames('=', AGENTID) }

to

SELECT * FROM Table WHERE AGENTID = @[AGENTID]

When you create procedures that you call with parameters such as the table name and unique key name, you
can use square bracket notation to generalize the expression:

Parameter KEY (Character)

Parameter TABLE (Character)

; Call me with the name of the table and the key

Perform SQL { SELECT * FROM [TABLE] WHERE wherenames('=',[KEY]) }

The wherenames() function takes three parameters: a SQL comparison operator (=, >=, <=, >, <, <>, LIKE,
NOT LIKE, !=) that defaults to "=" when you don't supply it; a logical operator (AND, OR) that defaults to
"AND"; and a list of field names.  You separate the comparison and logical operator parameters with
commas and enclose them in single quotes.  The list of field names can be an Omnis list with the names of
the fields to use in the WHERE clause in the first column of the list.

wherenames('>=', PCODE)

becomes

PCODE >= @[PCODE]

and

wherenames('<=',PCODE,PTOWN)

becomes

PCODE <= @[PCODE] AND PTOWN <= @[PTOWN]

and

wherenames('>','OR',PCODE,PTOWN)

becomes

PCODE > @[PCODE] OR PTOWN > @[PTOWN]

Putting /Q after a field or file causes the column names to be qualified by the table name.

wherenames('>','OR',AGENTID/Q,PTOWN)

becomes

AGENT.AGENTID > @[AGENTID] OR PTOWN > @[PTOWN]

Qualified names are useful when you are referring to tables you don't own or to multiple tables in a single
SQL statement.

