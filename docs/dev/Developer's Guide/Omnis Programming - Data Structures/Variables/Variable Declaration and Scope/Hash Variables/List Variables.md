# Numeric Field Comparisons

When comparing a hash variable to a file format field:

```omnis
If #1 = NUMBERFIELD
```

where `NUMBERFIELD` is a file format field, this comparison can often show an inequality between the two values, even though the application computed both numeric values in the same way. The difference is that the `#1` field has a greater precision (for example, `1.7822343`) than the `NUMBERFIELD` stored to 2 decimal places (for example, `1.78`). The `#1D2` notation affects only the displayed field value.

The solution is to use the `rnd()` function to round the fields to the same precision. You should code the above comparison for floating point numbers as:

```omnis
If rnd(#1,2) = NUMBERFIELD
```

# List Variables

The list variables `#L1` to `#L8` are lists (see above) with any structure you want to give them. The only difference between these and lists you define is the scope.