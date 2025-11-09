# Numbers

## Numeric Variables: #1 to #60

The numeric fields `#1` to `#60` are stored as real numbers but can be displayed with a fixed number of decimal places or as a floating decimal. Floating point numbers are formatted according to the value stored in `#FDP`.

### #1, #2, ..., #60

Numeric variables for storing positive and negative values. Initialized to zero, their values are retained when a new library is opened.

> **Note:** When comparing hash variables with file format fields, you must use the `rnd()` function. For example, `If rnd(#2,2) = FIELD` will ensure an exact comparison, assuming `FIELD` is a Number 2 dp type.

### Decimal Place Notation (#nnDx)

Numeric fields can be used with the notation `#nnDx`, which indicates the number of decimal places for that variable. The value of a numeric variable is always stored as a real number. Changing the decimal places only affects the way the number is displayed and not its stored value.

For example, `#3D2` will display the number held in the variable `#3` to 2 decimal places. The value of `x` can be in the range 0 to 15, meaning values are displayed with zero to 14 decimal places.

All numeric variables are set to zero decimal places when Omnis starts, and the number of decimal places for a particular variable is unaffected by changing to a different library from within Omnis.

### Floating Decimal Notation (#nnF)

The notation `#nnF` is used to display `#nn` as a floating decimal; this does not affect how the value is stored.

## #FDP

Numeric variable which specifies the format used for display or string conversion of a floating point number; it does not affect how the values are stored internally by Omnis. `#FDP` defaults to 12 for a newly selected library file.

### Positive #FDP Values

If `#FDP` is positive, then floating numbers are displayed with `#FDP` digits in decimal format if possible or in 'e' format otherwise.

**Example:** If `#FDP` equals +2:
- `45.456` is displayed as `45`
- `999` is displayed as `1.0e3`

In the case of `999`, there are too many whole numbers to be accommodated by the decimal format, and the figure is rounded and displayed in 'e' format. Note that 9.9 Ã— 10Â² becomes 1.0 Ã— 10Â³.

### Negative #FDP Values

If `#FDP` is negative, then floating numbers are always displayed with exactly `abs(#FDP)` digits in 'e' format.

**Example:** If `#FDP` equals -2:
- `45.456` is displayed as `4.5e+01` (i.e., 4.5 Ã— 10Â¹)