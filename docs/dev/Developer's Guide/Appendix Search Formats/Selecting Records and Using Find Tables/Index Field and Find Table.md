# Index Field and Find Table

Note that the order of the records defined by the `Find` command is defined by `NAME`, which is an indexed field and therefore has its own index table. The find table is in effect the `NAME` index table, and no further physical reordering of records is required.

Similarly, if a sort field defines the record ordering and is an indexed field:

```omnis
Set sort fields NAME

Set search name {S_LONDONERS}

Find first (Use search,Use sort)
```

The find table ordering is effectively the `NAME` index and no record loading or sorting takes place by choosing that index.

If Omnis can find no suitable indexes, or if you specify more than one sort field, Omnis has no choice but to read in the records to memory and physically sort them into the correct order. This takes time and memory, and always results in a working message dialog.

## Index Selection

As a general guide, Omnis will try to use the best index available unless you force it to use a particular index field in the `Find` or `Build list` command.

### Rules for Index Usage

These are the rules that Omnis uses:

- If there is a conflict between the record ordering defined by the index field and the sort field, the sort field takes precedence