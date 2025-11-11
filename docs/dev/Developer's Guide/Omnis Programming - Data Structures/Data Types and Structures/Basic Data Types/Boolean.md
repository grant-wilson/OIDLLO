# Numeric Format Characters

## Decimal Point

`q .`

Displays a decimal point (uses `$root.$prefs.$decimalpoint`)

## Thousand Separator

`q ,`

Displays a thousand separator (uses `$root.$prefs.$thousands`)

## Scientific Notation

`q E-, E+, e-, e+`

Display the number in scientific notation

## Literal Characters

`q $, -, +, (, )`

Display exactly as you type them in

# Boolean

A Boolean field holds single-byte values of true (yes), false (no), empty, or null. You should take care to give each Boolean field an initial value, because Omnis initializes Boolean fields to empty, not NO or null.

## Data Entry Behavior

When used in a data entry field in a window, Boolean fields are treated like fields of three characters in which any data entry is interpreted as a YES or NO. A `Y`, `YE`, or `1` is seen as YES while an `N` or `0` will suffice for No. If the field is a check box, you enter the Boolean value by clicking on the box. If you don't initialize the field and the user does not click on the box, the field has an empty value.

## Boolean Fields in Expressions

You can use Boolean fields in Omnis expressions. The numeric value is 1 for Yes values and 0 for No and empty values. NULL values are treated as undefined in numeric calculations. For example, `(null+1)` is null and `(null>1)` is null.

## String Conversion

When converted to character strings, Boolean fields can take values `"YES"`, `"NO"`, `"NULL"`, or empty `""`. In some cases, for example when setting up search criteria, you can enter values other than these for a Boolean field; in this case, Omnis converts them and matches them with empty. Thus, for example, the value `'FALSE'` is converted to empty, as are values like `SAM`, `HAPPY`, and so on.

## Boolean Format String

The Boolean format string contains up to three sections: the first formats true values, the second formats false values, and the third formats NULL or empty values. You can use the following formatting characters:

### Format Characters

`q t`

Displays "T" or "F" for true or false values

`q T`

Displays "True" or "False" for true or false values

`q y`

Displays "Y" or "N" for true or false values

`q Y`

Displays "Yes" or "No" for true or false values

`q 1`

Displays "1" or "0" for true or false values

`q O`

The letter "O"; displays "On" or "Off" for true or false values