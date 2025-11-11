# Index Selection and Optimization

The two indexes `NAME` and `TOWN` are considered as suitable candidates for reading in the records.

```omnis
Clear sort fields
Set search as calculation {(NAME = 'Smith') & (TOWN = 'London')}
Clear main file
Print report (Use search)
```

The two indexes `NAME` and `TOWN` are considered as suitable candidates for reading in the records depending on the relative numbers of records with "Smith" and "London". The order of the records printed is undefined and could be either `TOWN` or `NAME` order.

In the following examples, the optimizer is overridden by specifying an index in the `Build list` and `Find` commands:

```omnis
Build list from file on NAME {Use search}
; NAME is used whatever the search

Find first on NAME {Use search,Use sort}
```

## Compound and Case-Insensitive Indexes

Compound indexes are used by the optimizer whenever it seems most efficient. For example, if there is a compound index based on the concatenation of `FIELD_A` and `FIELD_B`, it is used in the following example to build the find table:

```omnis
Set sort field FIELD_A (Descending)
Set sort field FIELD_B (Descending)
Build list from file (Use sort)
```

If the sorts were not both descending, clearly the index would be of no use and a sorted find table would be built in memory.

If there is a choice to be made between a case-sensitive and case-insensitive index, the case-sensitive one is used. If the only index for a field is case-insensitive and that field is chosen as the best index, any find table built will be in case-insensitive order.