# Load external routine

Loads the specified external code into memory.

**Platform:** All

**Parameters:** 
- Routine name or File name/routine name
- Parameters list (optional)

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Load external routine [file-name/]routine-name [(parameter1[,parameter2]...)]
```

This command loads the specified external code into memory. The routine name can be given as the parameter. If the library/resource is not in the EXTERNAL/Omnis Extensions directory/folder, the name of the file containing the library/resource and the library/resource name within that file are given as parameters.

If the library/resource is already loaded or is not found, then the flag is cleared and no action is taken. If this command is included in a reversible command block, the library/resource is unloaded when the procedure terminates. If the library/resource is loaded in, it is then called with the mode set at `ext_load`.

Parameters can be passed to the external code by enclosing a comma-separated list of fields and calculations. If you pass a field name, for example, `Call external Maths1 (#1,#2)`, the external can directly alter the field value. Enclosing the field in brackets, for example, `Call external Maths1 ((#1),(#2))`, converts the field to a value and protects the field from alteration.

In the routine itself, the parameters are read using the usual `GetFldVal` or `GetFldNval` with the predefined references `Ref_parm1`, `Ref_parm2`, and so on. `Ref_parmcnt` gives the number of parameters passed. If the field name is passed as a parameter, `SetFldVal` or `SetFldNval` can be used with `Ref_parm1`, and so on, to change the field's value.

## Examples

```omnis
Load external routine {mathslib/sqroot} (value,#S1)
```