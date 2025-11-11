# Indexes and Searches

When searches are used, an index may be available that makes the searching more efficient. This choice of index will override any previously selected index. Searches on non-indexed fields will force Omnis to test every single record in the file.

Where reports and Find commands use a combination of sort fields and searches, Omnis uses a simple set of rules to choose the most efficient index as described earlier.

## Specifying an Index

If a `Find` or `Build list` command is given a specific indexed field, such as:

```omnis
Find on INDEX (Use search)
```

or

```omnis
Build list from file on INDEX (Use search)
```

Omnis will use the index you specify to load in the records. However, if you add a sort field that implies an index that conflicts with the specified index, the sort field takes priority. By leaving the index field blank and with no sort fields, you indicate that the ordering is not important and Omnis picks the index implied by the search.