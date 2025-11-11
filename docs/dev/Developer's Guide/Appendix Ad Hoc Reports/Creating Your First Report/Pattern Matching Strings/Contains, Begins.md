# Like Query

For direct access to Omnis data or SQL, the Like query uses a pattern matching system with wildcard characters `_` and `%`. The `%` character matches any sequence of characters, including an empty string; the `_` matches any single character. As with all the other query operators, you can enter these from the keyboard.

## Examples

```omnis
SU_CODE like P%,like C%
```

Matches field values: Prokofiev, Chopin, Crosse, Carulli.

```omnis
SU_CODE like BAN_
```

Matches field values BANK, BAND and BANE but not BANNER.

When two or more of these types of comparisons are used in a field's query line, the connecting logic is assumed to be OR; the first example is therefore interpreted as:

```omnis
SU_CODE like P% OR SU_CODE like C%
```

# Contains and Begins With

Contains and Begins With comparisons can be used for string values, either by typing in Contains or Begins With, or by selecting the required option from the popup menu. The query line:

```omnis
SU_CODE contains A, begins with B
```

Produces a table that includes the field values BRAN, BACH, BUTC and is interpreted as:

```omnis
(SU_CODE contains A) OR (SU_CODE begins with B)
```

For a SQL report, the Contains condition is translated into `WHERE Field LIKE %String%` and sent to the server. If you want to change the logic so that table entries must contain "A" AND begin with "B", you must insert another entry in the Field list for `SU_CODE` and split the query into two lines, separated by an AND. This is discussed in detail later.

# Ends With

Ends With is an option you can use with a SQL report that generates a WHERE clause that uses the Like query, e.g.

```omnis
SU_CODE Ends with t
```

Generates the SQL WHERE clause:

```omnis
WHERE SU_CODE like '%t'
```