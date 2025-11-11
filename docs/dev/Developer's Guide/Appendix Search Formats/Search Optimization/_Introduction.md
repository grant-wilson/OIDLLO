# Search Optimization

If a record fails any line of the search and the rest of the tests are linked by AND logic, the record is failed without further tests and the next record read in. For example, if most of the NAMES live in London, this search is inefficient because a large number of records are tested against "Phibbs":

```omnis
NAME = Phibbs

TOWN = London
```

The search format is stored inside Omnis as:

```omnis
(NAME='Phibbs'&(TOWN='London'))
```

The innermost set of parentheses is evaluated first for each record.

The automatic sorting of fields within each group may conflict with the most efficient comparison order, so it is sometimes necessary to split the group up with a logical AND or OR. In this case, a more efficient search is:

```omnis
TOWN = London

AND

NAME = Phibbs
```

The second ordering checks for the `NAME` value and then for each "Phibbs" entry, the `TOWN` comparison is made.