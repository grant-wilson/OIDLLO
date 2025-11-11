# Calculate and Constants

```omnis
Calculate obj1.$align as kRightJst
```

For example, aligns the object `obj1` to the right. In this case, `kRightJst` is the constant you specify for the object's attribute `$align`.

> **Note:** Although you can use the underlying numeric constants, it is a very good idea to use the predefined constants in your procedures instead. In addition to ensuring you're using the right constant, the code you write will be much more readable.

> **Warning:** Future versions of Omnis may change constant values to reflect architectural changes in the product. Conversion will take care of most changes, but using predefined constants will make it much more likely that conversion to future versions will be successful.

Omnis constants start with the letter "k". See the Omnis Reference manual for a complete list of constants and their meanings and for the use of constants with dot notation attributes. You can get a list of constants through the Field names window (F9/Cmnd-9).

## Type Conversion in Expressions

Omnis tries its best to figure out what to do with values of differing data types in expressions. For example, adding a number and a string generally isn't possible, but if Omnis can convert the string into a number, it will do so and perform the addition. Some other examples:

```omnis
Local variable LDATE (Date D m Y)

Calculate LDATE as 1200     ; 1200 is taken to be the number of days since 31st Dec 1900

Calculate LDATE as 'Jun 5 93'     ; convert string to date in format D m Y

OK message {  Answer is [jst(LDATE,'D:D M CY')]  }   ; reformat date for display

Calculate #1 as LDATE     ; sets #1 to 1200, the number of days
```

### Boolean Values

Boolean values have a special range of possibilities:

- `YES`, `Y`, or `1` indicate a true status
- `NO`, `N`, or `0` indicate a false status

> **Important:** `FALSE` and `TRUE` are not valid values; Omnis converts them to empty.

```omnis
Local variable LBOOL (Boolean)

Calculate LBOOL as 1
; is the same as...
Calculate LBOOL as 'Y'
; or
Calculate LBOOL as 'YES'

; or
Calculate LBOOL as 0
; 0, 'NO', 'N', etc., are the alternate Boolean values

OK message { The answer is [LBOOL] (i.e. YES)   }

Calculate LBOOL as 'fui'
; is the same as:
Calculate LBOOL as ''
```

### Number and String Conversion

You can convert any number to a string and any string that is a number in string form to a number.

```omnis
Local variable LCHAR (Character)
Local variable LNUM (Number floating dp)

Calculate LCHAR as 100

OK Message { [LCHAR], [2*LCHAR], and [con(LCHAR,'XYZ')] }
; Gives message output  100 200 and 100XYZ

Calculate LNUM as LCHAR

Calculate LCHAR as LNUM

OK Message { [LCHAR], [LNUM*LCHAR], and [con(LCHAR,'ABC')] }
; Gives message output  100 10000 and 100ABC
```