Numbers

abs()
mod()
exp()
not()
fact()
pwr()
int()
rnd()
ln()
sqr()
log()
Omnis provides various mathematical functions for manipulating numbers.

abs()

abs(number)
Returns the magnitude of a real number ignoring its positive or negative sign.
abs(1002)  ;; returns 1002
abs('-203.45')  ;; returns 203.45
abs('12ABC')  ;; returns 0

exp()

fact()

int()

ln()

log()

exp(number)
Returns e raised to the power of a given number, or 1e100 on overflow.
exp(0.5)  ;; returns 1.6487

fact(number)
Returns the factorial of a number rounded to an integer. If number<=0, then 1 is returned, and if
number>=70, then 1e100 is returned.
fact(4)  ;; returns 24, that is 4*3*2*1

int(number)
Returns the integer part of a number; it does not round to the nearest integer.
int(23.1056)  ;; returns 23
int('-2.66')  ;; returns -2
abs(int(-1.999))  ;; returns 1

ln(number)
Returns the log to base e (the natural logarithm) of a number; or -1e100 if number<=0.
ln(exp(.5))  ;; returns 0.5

log(number)
Returns the log to base 10 of a number; or -1e100 if number<=0.
log(100)  ;; returns 2
log(0.001)  ;; returns -3

mod()

not()

mod(number1,number2)
Returns the remainder of a number division, that is, when number1 is divided by number2 to
produce a remainder; it is a true modulus function.
mod(6,4)    ;; returns 2
mod(9,1.5)  ;; returns 0
mod(4,6)    ;; returns 4
mod(-5,-2)  ;; returns -1
mod(5,-2)   ;; returns 1

not(expression)
Returns the Logical Not of an expression. All expressions in Omnis have a Boolean (truth) value.
Firstly, non-zero numeric values (including negative values) are TRUE, zero values are FALSE.
Secondly, string values are TRUE or FALSE depending on their numeric equivalent. String '1'
has boolean value 1, therefore not('1') is 0. 'Bill' has boolean value 0, 'YES' has numeric value 0.
not(2501)  ;; returns 0
not('Hello there!')  ;; is the same as not(0) which returns 1

The numeric value of an expression that evaluates to true is 1, therefore not(true) is 0. Similarly,
not(false) is 1.
not(31<45)  ;; is the same as not(true) which returns 0

pwr()

rnd()

sqr()

pwr(number,power)
Raises a number to a power.
pwr(2,5)  ;; returns 32
pwr(21.37,0.831)  ;; returns 12.74 approx
int(pwr(1.105,5)) ;; is the same as int(1.65) which returns 1

rnd(number,dp)
Rounds a number to a specified number of decimal places or dp.
rnd(2.105693,5)  ;; returns 2.10569
rnd(2.105693,3)  ;; returns 2.106
rnd(0.5,0)  ;; returns 1

It is often essential to use the rnd() function when comparing values of hash variables with field
values to round the values to the same precision. For example
If rnd(#1,2) = NUMBERFIELD  ;; if NUMBERFIELD is a Number 2 dp

; do what's expected

Else...

sqr(number)
Returns the square root of a number. Omnis defines the square root of a negative number X as
sqr(abs(X)).
sqr(100)  ;; returns 10
sqr('-301.56')  ;; returns 17.37 approx
mid('Omnis',sqr(16),2)  ;; returns 'is'

