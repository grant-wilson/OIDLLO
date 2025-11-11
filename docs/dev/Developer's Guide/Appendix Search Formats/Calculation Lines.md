# Calculation Lines

A calculation line allows you to enter a calculation that will be evaluated to either zero (FALSE) or non-zero (TRUE). The outcome of the calculation decides whether a particular record passes the search condition.

## Entering a Calculation Line

To enter a calculation line:

- Click on the **Calculation** button in the Mode box
- Enter the calculation in the Calculation box

The two previous examples would be entered like this:

| FIELD | MODE | VALUE/CALCULATION |
|-------|------|-------------------|
| 1     | CAL  | NAME='Smith'      |

| FIELD | MODE | VALUE/CALCULATION |
|-------|------|-------------------|
| NAME  | #S1  |                   |
| 1     | CAL  |                   |

> **Note:** For character strings such as 'Smith', quotes are necessary when they are entered in calculations but not in comparisons (see previous examples).

## Precision and Data Type Handling

Calculation lines avoid the problems associated with the string conversion of comparison lines, but when comparing numbers stored to different precision, it is well worth rounding the fields with the `rnd()` function to make absolutely sure that values that look like 1.20, for example, are not really 1.200000456.

| FIELD    | MODE | VALUE/CALCULATION |
|----------|------|-------------------|
| 1        | CAL  | NUM_FLD=rnd(#1,2) |
| 2        | CAL  | DATE_FLD=dat(#S1) |
| 3        | CAL  | BOOL_FLD=1        |

## Query Optimization

Search calculations are optimized for query speed by choosing the best index based on the fields used in the calculation. Index optimization is discussed later.