# Number

A number is an integral or floating point number having various storage and value characteristics. The following table summarizes the different subtypes of number.

## Number Types

| Number type (dp = "decimal places") | Storage (bytes) | Range |
|-------------------------------------|-----------------|-------|
| short integer | 1 | 0 to 255 |
| long integer | 4 | -2,000,000,000 to +2,000,000,000 |
| short 0 dp | 4 | -999,999,999 to +999,999,999 |
| short 2 dp | 4 | -9,999,999.99 to +9,999,999.99 |
| floating dp | 8 | approx -1E100 to +1E100 (16 significant digits) |
| number 0 dp | 8 | -999,999,999,999,999 to +999,999,999,999,999 |
| number 1 dp | 8 | -99,999,999,999,999.9 to +99,999,999,999,999.9 |
| number 2 dp | 8 | -9,999,999,999,999.99 to +9,999,999,999,999.99 |
| number 3 dp | 8 | -999,999,999,999.999 to +999,999,999,999.999 |
| number 4 dp | 8 | -99,999,999,999.9999 to +99,999,999,999.9999 |
| number 5 dp | 8 | -9,999,999,999.99999 to +9,999,999,999.99999 |
| number 6 dp | 8 | -999,999,999.999,999 to +999,999,999.999,999 |
| number 8 dp | 8 | -9,999,999.999,999,99 to +9,999,999.999,999,99 |
| number 10 dp | 8 | -99,999.999,999,999,9 to +99,999.999,999,999,9 |
| number 12 dp | 8 | -999.999,999,999,999 to +999.999,999,999,999 |
| number 14 dp | 8 | -9.999,999,999,999,99 to +9.999,999,999,999,99 |

## Working with Floating Point Numbers

**⚠️ Important:** There are many pitfalls in using floating point numbers in programming. Computers do not represent these numbers exactly, only approximately within the precision of the machine. This can lead to all kinds of anomalous problems with comparison of values, particularly with equality comparisons. Two floating point numbers may differ by an infinitesimal amount depending on the technique used to generate the values, even though logically they should be the same.

In general, you should not use equality comparisons with floating point numbers. If you are working with "fixed-point" data such as money values, use scaled integers for comparison and arithmetic. For example, instead of comparing two floating-point variables `F1` and `F2` containing the amounts $5.00 and $10.00, compare two integer variables `I1` and `I2` containing 500 and 1000. Display `I1 * .01` when you need a decimal value. You can also use the `rnd()` function to round the numbers to a certain number of decimal places.

## Format String Symbols

Numbers can use the following symbols in a format string:

- **`0`** — zero; displays a digit; displays leading or trailing zeros for the format length; rounds to number of decimal places

- **`#`** — displays a digit as for `0` but does not display leading or trailing zeros

- **`?`** — displays a digit as for `0` but displays a space for leading or trailing spaces for the format length