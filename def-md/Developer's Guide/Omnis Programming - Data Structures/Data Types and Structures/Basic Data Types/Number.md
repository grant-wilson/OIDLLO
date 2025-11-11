Number
A number is an integral or floating point number having various storage and value characteristics.  The
following table summarizes the different subtypes of number.

Number type (dp
= "decimal
places")
short integer
long integer
short 0 dp
short 2 dp
floating dp
number 0 dp
number 1 dp
number 2 dp
number 3 dp
number 4 dp
number 5 dp
number 6 dp
number 8 dp
number 10 dp
number 12 dp
number 14 dp

Storage
(bytes)

Range

1
4
4
4
8
8
8
8
8
8
8
8
8
8
8
8

0 to 255
-2,000000,000 to +2,000,000,000
-999,999,999 to +999,999,999
-9,999,999.99 to +9,999,999.99
approx -1E100 to +1E100 (16 significant digits)
-999,999,999,999,999 to +999,999,999,999,999
-99,999,999,999,999.9 to +99,999,999,999,999.9
-9,999,999,999,999.99 to +9,999,999,999,999.99
-999,999,999,999.999 to +999,999,999,999.999
-99,999,999,999.9999 to +99,999,999,999.9999
-9,999,999,999.99999 to +9,999,999,999.99999
-999,999,999.999,999 to +999,999,999.999,999
-9,999,999.999,999,99 to +9,999,999.999,999,99
-99,999.999,999,999,9 to +99,999.999,999,999,9
-999.999,999,999,999 to +999.999,999,999,999
-9.999,999,999,999,99 to +9.999,999,999,999,99

(cid:83)(cid:32) There are many pitfalls in using floating point numbers in programming.  Computers do

not represent these numbers exactly, only approximately within the precision of the
machine.  This can lead to all kinds of anomalous problems with comparison of values,
particularly with equality comparisons.  Two floating point numbers may differ by an
infinitesimal amount depending on the technique used to generate the values, even though
logically they should be the same.  In general, you should not use equality comparisons
with floating point numbers.  If you are working with “fixed-point” data such as money
values, use scaled integers for comparison and arithmetic.  For example, instead of
comparing two floating-point variables F1 and F2 containing the amounts $5.00 and
$10.00, compare two integer variables I1 and I2 containing 500 and 1000.  Display I1 *
.01 when you need a decimal value.  You can also use the rnd() function to round the
numbers to a certain number of decimal places.

Numbers can use the following symbols in a format string:

q 0

zero; displays a digit; displays leading or trailing zeros for the format length; rounds to number of
decimal places

q #

displays a digit as for 0 but does not display leading or trailing zeros

q ?

displays a digit as for 0 but displays a space for leading or trailing spaces for the format length

