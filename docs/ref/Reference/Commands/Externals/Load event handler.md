# Load event handler

This command makes the specified external routine an event handler, enabling the routine to show its own windows, put its own menus on the menu bar, act as its own event filter, and so on.

**Platform:** All

**Parameters:** 
- Routine name or File name/routine name
- Parameters list (optional)

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Load event handler [file-name/]routine-name [(parameter1[,parameter2]...)]
```

## Description

Event handlers are modules of code which, when loaded, form part of the Omnis event processing loop. Events are passed to the external before being handled by Omnis. As each call to the external takes place, it can identify whether to take appropriate action. If the event handler returns a flag false, Omnis then knows that the event was meant for Omnis and the external has ignored it.

The routine name can be given as the parameter. If the library/resource is not in the EXTERNAL directory or Omnis Extensions folder, the name of the file containing the library/resource and the name of the library/resource within that file are given as parameters. If no file name is given, then the current dynamic link library/resource is searched for the specified routine name.

When the procedure is called, any existing event handler is not unloaded but continues to be called along with the new handler. The flag is cleared if the routine cannot be loaded. If the command is included in a reversible command block, then it is reversed when the procedure terminates, and the event handler is unloaded.

Parameters can be passed to the external code by enclosing a comma-separated list of fields and calculations. If you pass a field name, for example, `Call external Maths1 (#1,#2)`, the external can directly alter the field value. Enclosing the field in brackets, for example, `Call external Maths1 ((#1),(#2))`, converts the field to a value and protects the field from alteration.

In the routine itself, the parameters are read using the usual `GetFldVal` or `GetFldNval` with the predefined references `Ref_parm1`, `Ref_parm2`, and so on. `Ref_parmcnt` gives the number of parameters passed. If the field name is passed as a parameter, `SetFldVal` or `SetFldNval` can be used with `Ref_parm1`, and so on, to change the field's value.