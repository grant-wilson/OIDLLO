# Other parameters are optional

This command causes subsequent parameter variables to be treated as optional and turns off the "Too many parameter variables" checking.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Other parameters are optional
```

When a set of field values is passed from a calling procedure to a called procedure, a check is automatically carried out to make sure that all the parameter variables, set up with the `Parameter` command, have corresponding values to place in them. If there are too many parameter variables for the available values from the calling procedure, an error is generated at run time.

For example:

```omnis
Calling procedure
-----------------
Call procedure 60 (I_DATE,I_AMNT)

Called Procedure 60
-------------------
Parameter PARAM_DATE (Short Date 1900)
Parameter PARAM_AMNT (Number 2 dp)
Parameter PARAM_NUM (Short Number 0 dp)
; This generates an error
```

The `Other parameters are optional` command causes the extra parameters to be initialized as empty and prevents the error from being generated. Here is the error-free version:

```omnis
Calling procedure
-----------------
Call procedure 60 (I_DATE,I_AMNT)

Called Procedure 60
-------------------
Parameter PARAM_DATE (Date D m Y)
Parameter PARAM_AMNT (Number 2 dp)
Other parameters are optional
Parameter PARAM_NUM (Short number 2 dp)
; No error since PARAM_NUM is optional
```

There is no built-in error checking for passing too many parameters, but `%0` can be used to check if necessary. `%0` contains the number of values passed to the called procedure.

```omnis
Calling procedure
-----------------
Call procedure 60 (I_DATE,I_AMNT,I_NUM,I_TAX)

Called Procedure 60
-------------------
If %0>>3
   OK message {Procedure 60 reports too many parameters}
End If
Parameter PARAM_DATE (Date D m Y)
Parameter PARAM_AMNT (Number 2 dp)
Parameter PARAM_NUM (Short number 2 dp)
```

A runtime error occurs if a Field name type parameter does not have a field name in the corresponding position of the parameter list.