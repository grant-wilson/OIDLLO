# Search Calculations

The `Set search as calculation` command allows you to set up a search within a procedure without defining a search format:

```omnis
Set search as calculation {mid(NAME,1,1)='B'}
; Selects names beginning with 'B'
Find first (Use search)
```

A search calculation can also be entered as part of a search format as described earlier, and the following points apply to both types of calculation.

## SQL Comparison

For direct access to Omnis data files, Omnis does not support a full query language along the lines of SQL-based systems. The concept of a find table is close to the SQL query.

For example, this SQL query:

```sql
SELECT * FROM FCLIENTS WHERE FCLIENTS.TOWN = 'Washington'
```

can be implemented in Omnis as:

```omnis
Set main file {FCLIENTS}
Clear main file
Find on TOWN (Exact match) {'Washington'}
```

The `Find` command builds a find table (in this case, based on the `TOWN` index) for which the `TOWN` index value is "Washington". The first record in the table is loaded into the record buffer, and subsequent `Next` or `Previous` commands use the current table just as a `Fetch` would in SQL. When the end of the table is reached, the `Next` command sets the flag to false.

If an Omnis DAM is used to open a SQL channel to an Omnis data file, a full SQL query language can be used against an Omnis data file.

## Relational Queries

With direct access to Omnis data, relational queries can be created using find tables. For example, the SQL query:

```sql
SELECT * FROM Authors, Publishers where Authors.city = Publishers.city
```

can be implemented in Omnis using the `Enable relational finds` command and a simple search calculation:

```omnis
Enable relational finds {PUBLISHERS,AUTHORS}
Set search as calculation {PUBCODE = AUTHCODE & AREACODE = 'X'}
Find first on PUBLISHER (Use search)
; Now print records
OK message {First record is [AUTHOR_NAME]}
```

## Sorted Tables

The SQL `ORDER BY` clause can be implemented using sort fields. Sorted tables are available with the `Find first` and `Find last` commands:

```omnis
Set main file {AUTHORS}
Clear main file
Set search as calculation {ADVANCE > 5700}
Clear sort fields
Set sort field TYPE
Find first on A_CITY (Use search,Use sort)
If flag true
   Redraw windows
End If
```