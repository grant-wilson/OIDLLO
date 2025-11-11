# Outer Joins

Outer joins are used when you want to display ALL rows from one table, and those rows from a related table if the key field matches. 

When key fields (rather than connections) are used to define joins in Omnis data, the outer join can be entered as:

```omnis
KEYFIELD = FKEY,Is Null
```

where the key fields are from different files.

For Ad hoc reports using direct Omnis data access with connections between the files, an outer join is not possible.