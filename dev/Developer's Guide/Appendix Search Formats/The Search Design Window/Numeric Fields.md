# Field Mode Value/Calculation

## Basic Field Syntax

```omnis
FIELD MODE VALUE/CALCULATION

1 NAME = Smith
```

```omnis
FIELD MODE VALUE/CALCULATION

1 NAME = [#S1]
```

## String Comparison Handling

Comparison lines are dealt with by Omnis as strings of characters. You must be careful when comparing numeric, date, time and Boolean fields. Omnis converts the strings to the same type as the field before performing the comparisons.

**Note:** Omnis allows dates, times and Booleans to be abbreviated.

**Tip:** The Edit menu options Cut, Copy, Paste and Clear can be used on the selected line of the search format.

## Numeric Fields

A numeric field in square bracket notation is always evaluated as a string, so that a comparison like this:

```omnis
1 NUMBER_FIELD = [#1]
```

can fail because some of the information in `#1` might be lost during the string conversion. 

For example, if `#1=1.28`, then `[#1]` would be evaluated as `1`. If `NUMBER_FIELD` is a 2dp number, `[#1D2]` should be used to format the `#1` string representation.