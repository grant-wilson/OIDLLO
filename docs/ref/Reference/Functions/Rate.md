# Financial Functions

The financial functions `ann()`, `anna()`, and `cmp()` provide calculations for annuities and compound interest. `ann()` and `anna()` calculate unknown values for annuities (with payments in arrears and in advance, respectively), while `cmp()` calculates the compound interest multiplier.

## ann()

### Syntax:
```omnis
ann(rate,nper,pmt,pv,fv[,prd])
```

Evaluates an unknown for an annuity.

The first five arguments are obligatory, but any one of them can be replaced by `'?'` which represents the unknown value to be returned by the function.

**Parameters:**
- `rate` - The interest rate per payment period
- `nper` - The number of payment periods (must be an integer greater than zero)
- `pmt` - The payment made to you (or by you) at the end of each period
- `pv` - The amount paid to you (or by you) at the start of the first period
- `fv` - The amount paid to you (or by you) at the end of the final period
- `prd` - Optional. Represents a specific period between 1 and `nper`, used for obtaining the split of interest and capital payments in that period

The convention is that positive values for `pmt`, `pv`, and `fv` denote a payment made to you, and negative amounts denote a payment made by you. It is important to ensure that `rate`, `nper`, and `pmt` all refer to the same period length. The annuity is evaluated so that the sum of all payments made to you (or by you) when compounded at the interest rate evaluates to zero.

### Example:
```omnis
;; A 25 year mortgage for $30000 at 11% pa interest payable monthly in arrears
ann(.11/12,25*12,'?',30000,0)  ;; returns -294.03
```

## anna()

### Syntax:
```omnis
anna(rate,nper,pmt,pv,fv)
```

Evaluates an unknown for an annuity in advance.

The `anna()` function works in the same way as the `ann()` function except that annuities in advance are calculated. The payments are assumed to be made at the start of each period instead of the end of each period.

### Example:
```omnis
;; Using the same mortgage scenario, but with payments made in advance
anna(.11/12,25*12,'?',30000,0)  ;; returns -291.36
```

## cmp()

### Syntax:
```omnis
cmp(rate,periods)
```

Returns the compound interest multiplier for a given interest rate over a given number of periods. This function evaluates the expression `(1+(rate/100))^periods`, where the interest rate is given by `rate/100`.

### Examples:
```omnis
;; The following approximations are correct to 2 decimal places
cmp(10,10) = (1+(10/100))10  ;; returns 2.59 approx
cmp(15,25) = (1+(15/100))25  ;; returns 32.92 approx
cmp(5,0.5) = (1+(5/100))0.5  ;; returns 1.02 approx
```