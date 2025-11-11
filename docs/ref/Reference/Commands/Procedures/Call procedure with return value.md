# Call procedure with return value

This command causes procedure execution to jump to another command procedure and accepts a value back from the called procedure. This enables you to avoid repeating a common set of instructions by using a procedure which can return a result to the calling procedure.

**Platform:** All

**Parameters:**
- Return field
- Number or Format name/number
- Parameters list

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Call procedure [format-name/]number [(parameter1[,parameter2]...)] [{procedure-name}] with return value return-field
```

## Description

The field name used to hold the return value can be a local variable, for example, `%RESULT`. The called procedure uses the `Set return value` command to set up the value to be returned; if a value is not set up, an empty field value is returned. If the returned value (or calculation) requires conversion to the data type of the specified field, it is performed by Omnis.

A called procedure is normally identified by its format name and procedure number, for example, `MMENU/23`, or by the notation for the procedure. The format can be either a menu format or a window format. The menu does not have to be installed on the menu bar nor the window open. A menu procedure can be chosen from the parameter list displayed in the parameter entry box but a window procedure must be entered by typing its Name/Number. If the called procedure is found in the same format as the calling command, then only its number is required.

It is always possible to call a procedure by using any notation which refers to that procedure, for example `$cformat.$procs.name`.

## Examples

```omnis
Local variable Var1 (Character 10000000)
Local variable Var2 (Character 10000000)
Local variable Var3 (Character 10000000)
Calculate Var1 as 'One'
Calculate Var2 as 'Two'
Call procedure STARTUP/60 (Var1,Var2) with return value Var3
OK message {Var1=[Var1];Var2=[Var2];Var3=[Var3]}
; Says: Var1=One;Var2=Changed Value;Var3=OneTwo
```

```omnis
60. Called procedure
--------------------
Parameter P1 (Character 10000000)
Parameter P2 (Field name)
; P2 now references Var2
; Var2 will be equal to P2 at end of procedure
Set return value {con(P1,P2)}
Calculate P2 as 'Changed Value'
```

## See also

Call procedure, Parameter