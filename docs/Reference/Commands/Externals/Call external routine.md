# Call external routine

Calls an external routine with mode `ext_call`, allowing you to execute external code and optionally pass parameters that can be modified by the external routine.

**Platform:** All

**Parameters:** 
- Routine name or File name/routine name
- Parameters list (optional)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Call external routine [file-name/]routine-name [(parameter1[,parameter2]...)]
```

This command calls an external routine with mode `ext_call`. The flag is set if the external routine can be found and the call can be made. This does not necessarily mean that the external code has executed correctly. The flag is cleared if the routine is not found. Note that the routine cannot use the flag to pass information back to the procedure.

Parameters can be passed to the external code by enclosing a comma-separated list of fields and calculations. If you pass a field name, for example, `Call external routine Maths1 (#1,#2)`, the external can directly alter the field value. Enclosing the field in parentheses, for example, `Call external routine Maths1 ((#1),(#2))`, converts the field to a value and protects the field from alteration.

In the routine itself, the parameters are read using the usual `GetFldVal` or `GetFldNval` with the predefined references `Ref_parm1`, `Ref_parm2`, and so on. `Ref_parmcnt` gives the number of parameters passed. If the field name is passed as a parameter, `SetFldVal` or `SetFldNval` can be used with `Ref_parm1`, and so on, to change the field's value.

## Examples

```omnis
Call external routine Mathslib/sqroot (#1)
```