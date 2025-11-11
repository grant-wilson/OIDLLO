# Call external with return value

This command calls an external routine with mode `ext_call` and returns a value from the external in the specified field.

**Platform:** All

**Parameters:**
- Return field
- Routine name or File name/routine name
- Parameters list

**Reversible:** NO

**Flag affected:** YES

## Syntax

```omnis
Call external [file-name/]routine-name [(parameter1[,parameter2]...)] with return value return-field
```

## Description

The return value is placed in the specified field by the external code using the predefined field reference `Ref_returnval` with the functions `SetFldVal` or `SetFldNval`. 

The flag is set if the external routine can be found and the call can be made. This does not necessarily mean that the external code has executed correctly. The flag is cleared if the routine is not found. Note that the routine cannot use the flag to pass information back to the procedure.

Parameters can be passed to the external code by enclosing a comma-separated list of fields and calculations. If you pass a field name, for example, `Call external Maths1 (#1,#2)`, the external can directly alter the field value. Enclosing the field in brackets, for example, `Call external Maths1 ((#1),(#2))`, converts the field to a value and protects the field from alteration.

In the routine itself, the parameters are read using the usual `GetFldVal` or `GetFldNval` with the predefined references `Ref_parm1`, `Ref_parm2`, and so on. `Ref_parmcnt` gives the number of parameters passed. If the field name is passed as a parameter, `SetFldVal` or `SetFldNval` can be used with `Ref_parm1`, and so on, to change the field's value.

## Examples

```omnis
Call external Mathslib/sqroot (#1) with return value #2
```