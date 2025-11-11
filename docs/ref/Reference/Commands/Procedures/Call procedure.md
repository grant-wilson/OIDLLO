# Call procedure

Calls and executes another command procedure, optionally passing parameters, then returns control to the calling procedure.

**Platform:** All

**Parameters:** Format name/number, Parameters list

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Call procedure [format-name/]number [(parameter1[,parameter2]...)]
```

## Description

The `Call procedure` command causes procedure execution to jump to another command procedure. This enables Omnis to execute a set of commands which is not next in the procedure, allowing you to avoid repeating common sets of instructions. When a procedure is called, Omnis executes the commands contained in the called procedure, which can be from the same or another format. Once these commands have been executed, control returns to the original procedure. For example, the called procedure could perform preliminary checking before a record is processed.

A called procedure is normally identified by its format name and procedure number, for example, `MMENU/23`, or by the notation for that procedure. The format can be either a menu format or a window format. The menu does not have to be installed on the menu bar nor the window open. A menu procedure can be chosen from the parameter list displayed in the parameter entry box, but a window procedure must be entered by typing its Name/Number. If the called procedure is found in the same format as the calling command, then only its number is required.

```omnis
Call procedure STARTUP/60 (p1,p2) {Process data}
; -> Omnis executes the commands in procedure 60 and
; <- returns to the next command in the original procedure.
```

The Omnis built-in menu options can be called if the menu is available (runtimes disable Design menu options, and so on). The `Test if command available` command allows you to check whether the menu option is available. Calling a standard menu option which is not available does nothing.

```omnis
Test if command available *File/11050 {Change data file}
If flag true
    Call procedure *File/11050 {Change data file}
End If
```

It is always possible to call a procedure by using any notation which refers to that procedure. This method avoids problems associated with moving a procedure from one line of menu to another, for example:

```omnis
Call procedure $cformat.$procs.//Get record//
```

## Passing Parameters

The `Call procedure` command can take an optional list of field names or calculations which are passed to the called procedure. The fields or calculations are enclosed in parentheses following the name and number of the procedure, with each parameter separated by a comma, for example:

```omnis
Call procedure STARTUP/60{End of month}(INV_DATE,INV_TOTAL,INV_NET*15/100)
```

The parameters are taken in the order they appear in the command and placed in the parameter variables set up by the called procedure. The called procedure uses the `Parameter` command to set up variables to hold the values passed to it. The first value in the parameter list (`INV_DATE` in the example above) is placed in the first parameter variable set up in the called procedure, the second (`INV_TOTAL`) is placed in the second parameter variable, and so on. 

If the called procedure contains the `Other parameters are optional` command, no error is generated if there are too few parameters passed to the called procedure; otherwise a runtime error is generated. There is no automatic checking for too many parameters being passed. If you want to pass an actual field name, and not the value of that field, then you must enclose the field name in quotes.

## Passing by Reference

You can pass a reference to a field by using the special parameter variable type 'Field name' (scroll to the bottom of the parameter field type list to select 'Field name'). This means that the called procedure can make changes to the field passed to it. For example:

```omnis
Call procedure 10 (NUMBER1)
10. Called Procedure
Parameter P1 (Field name)
Calculate P1 as 25
; NUMBER1 and P1 are now changed to 25
```

## Recursion

Omnis will allow a procedure to call itself, for example:

```omnis
70. Procedure
Procedure commands
...
Call procedure 70
```

Omnis will run out of memory if a procedure repeatedly calls itself. All hash variables are global, that is, there is only one set of `#S1...#S5`, `#1...#60`, and so on, in all levels.

## See also

- Parameter
- Other parameters are optional
- Test if command available