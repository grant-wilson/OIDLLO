(cid:73)(cid:32) Omnis SQL does not support the ANSI standard syntax alias.*, meaning all the columns
from the table to which the alias refers.  Also, if you use something other than a library
name, or a name that Omnis cannot recognize as a library name, you will get a syntax
error.

Function Reference

function_reference ::=
scalar_function
| aggregate_function

A function reference is either a scalar function or an aggregate function.  Scalar functions operate on each
row of data in the select; aggregate functions operate on groups of rows.
(cid:73)(cid:32) The ANSI SQL standard has no scalar functions.
scalar_function ::=

scalar_function_name ( value_expression_comma_list )

There are quite a number of scalar functions:

Function
ABS
ACOS

ASCII

ASIN
ATAN

ATAN2

CHARINDEX

CHR

COS
DAT

DIM

Purpose
absolute value of a number
angle in radians, the cosine of which is a specified
number
ASCII character corresponding to an integer between 0
and 255, inclusive
the angle in radians whose sine is the specified number
the angle in radians whose tangent is the specified
number
the angle in radians whose tangent is one number
divided by another number
the starting character position of one string in a second
string
ASCII character corresponding to an integer between 0
and 255, inclusive
cosine of a number
converts a date string or number to a date value using a
format string (see Omnis Reference manual for details)
increments a date string by some number of months (see
Omnis Reference)

Parameters
number
number

integer

number
number

number 1, number 2

index string, source
string
integer

number
date string or number,
format string
date string, months

Function
DTCY

DTD

DTM

DTW

DTY

EXP

INITCAP

LENGTH
LOG
LOG10

Purpose
a string containing the year and century of a date string
(see Omnis Reference)
a string containing the day part of a date string or a
number representing the day of the month, depending
on the context (see Omnis Reference)
a string containing the month part of a date string or a
number representing the month of the year, depending
on the context (see Omnis Reference)
a string containing the day of the week part of a date
string or a number representing the day of the week,
depending on the context (see Omnis Reference)
a string containing the year part of a date string or a
number representing the year, depending on the context
(see Omnis Reference)
exponential value of a number (e raised to the number
power)
transforms string by capitalizing the initial letter of each
word in the string and lower-casing every other letter
number of characters in a string
natural (base e) logarithm of a number
base 10 logarithm of a number

Parameters
date string

date string

date string

date string

date string

number

string

string
number
number

Function
LOWER
MOD
POWER

ROUND

SIN
SQRT
STRING
SUBSTRING

TAN

UPPER

Purpose
transforms string by lower-casing all letters
modulus of a number given another number
the value of a number raised to the power of another
number
rounds a number to an integer number of significant
digits
sine of a number
square root of a number
concatenates some number of strings into a string
extracts part of a string starting at a given index and
moving a certain number of characters
tangent of a number

transforms a string by

 upper-casing all letters

Parameters
string
number, modulo number
number, power

number, significant
digits
number
number
string[, string, ...]
string, start index, length

number

string

aggregate function ::=
COUNT(*)

| aggregate function name ( DISTINCT column reference )
| aggregate function name ( [ ALL ] value expression

aggregate_function_name ::=

AVG | MAX | MIN | SUM | COUNT

