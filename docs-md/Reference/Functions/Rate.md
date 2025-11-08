Rate

ann()
anna()
cmp()
ann() and anna() calculate an unknown for an annuity, and cmp() calculates the compound interest
multiplier.

ann()

ann(rate,nper,pmt,pv,fv[,prd])
Evaluates an unknown for an annuity.
The first five arguments are obligatory, but any one of them can be replaced by '?' which is the
unknown value returned by the function.
Parameters: rate is the interest rate per payment period. nper is the number of payment periods,
which should be an integer greater than zero. pmt is the payment made to you (or by you) at the
end of each period. pv is the amount paid to you (or by you) at the start of the first period. fv is
the amount paid to you (or by you) at the end of the final period. prd is optional and represents a
specific period which must be between 1 and nper; it is used for obtaining the split of interest and
capital payments in a period.
The convention is that positive values for pmt, pv and fv denote a payment made to you, and
negative amounts denote a payment made by you. It is important to ensure that rate, nper and
pmt all refer to the same period length. The annuity is evaluated so that the sum of all payments
made to you (or by you) when compounded at the interest rate evaluates to zero.

anna()

cmp()

For example, a 25 year mortgage for $30000 at 11% pa interest payable monthly in arrears has
monthly payments, paid by you, equal to:
ann(.11/12,25*12,'?',30000,0)  ;; which returns -294.03

anna(rate,nper,pmt,pv,fv)
Evaluates an unknown for an annuity in advance.
The anna() function works in the same way as the ann() function except that annuities in advance
are calculated. The payments are assumed to be made at the start of each period instead of the end
of each period. For example, using the same arguments as those used for the first example for
ann(), but using the anna() function, where the mortgage payments are assumed to be made in
advance, the monthly payment is:
anna(.11/12,25*12,'?',30000,0)  ;; which returns -291.36

cmp(rate,periods)
Returns the compound interest multiplier for a given interest rate over a given number of periods,
that is, cmp() evaluates the expression (1+(rate/100))periods; the interest rate is given by the
argument rate/100.
The following approximations are correct to 2 decimal places.
cmp(10,10) = (1+(10/100))10  ;; returns 2.59 approx
cmp(15,25) = (1+(15/100))25  ;; returns 32.92 approx
cmp(5,0.5) = (1+(5/100))0.5  ;; returns 1.02 approx

