# Search Logic and Optimization

Similarly, if there is a group of lines connected by OR logic, as soon as one line passes, Omnis passes over the rest until an AND connection is found before continuing to test the record. This intelligent interpretation is completely automatic and does not normally concern the library designer.

## Choosing Indexes

When a search format is used, indexes can significantly speed up a search. Search calculations are optimized automatically but comparisons can be tuned for maximum efficiency by the developer. The first indexed field in the last group in the format is chosen as the index. In an earlier search example (which uses `STATE`, `CITY`, `AREA`), `AREA` is the indexed field. Omnis steps through all the `AREA` codes of 100000 and carries out the other comparisons on each one. In this case, the search is optimized for cases where there are only a few `AREA` codes equal to 100000.

## Search Calculations

Search calculations are optimized automatically by Omnis provided that you do not override the optimizer by specifying an order that implies an index. The optimizer works by taking a sample of records using the index fields in the search and deciding which index is the most efficient.

In the following examples, the commands `Find first`, `Find`, `Build list from file`, and `Print report` do not have any specified indexes. Thus Omnis is able to use the built-in optimizer to choose an index.

```omnis
Set sort field {TOWN}
Set sort field {AREACODE}
Set search as calculation {(NAME = 'Smith') & (TOWN = 'London')}
Find first (Use search,Use sort)
```

The two indexes `NAME` and `TOWN` are considered as suitable candidates for reading in the records depending on the relative numbers of records with 'Smith' and 'London'. If there were no indexes available, the sequence number index would have to be used, i.e. records are read in the order they were entered.

```omnis
Set search as calculation {(NAME = 'Smith') & (TOWN = 'London')}
Clear main file
Find (Use search)
```

The two indexes `NAME` and `TOWN` are considered as suitable candidates for reading in the records depending on the relative numbers of records with "Smith" and "London". The order of the records is undefined (since no sort field has been specified) and could be either `TOWN` or `NAME` order.

```omnis
Set sort field {TOWN}
Set sort field {AREACODE}
Set search as calculation {(NAME = 'Smith') & (TOWN = 'London')}
Clear main file
Build list from file (Use search,Use sort)
```