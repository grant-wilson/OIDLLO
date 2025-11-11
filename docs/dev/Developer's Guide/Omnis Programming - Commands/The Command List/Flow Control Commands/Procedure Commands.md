# Procedure Commands

## Calling Procedures

You can branch into different procedures with the `Call procedure` command. This command lets you pass parameters to the called procedure. The `Call procedure with return value` command lets the called procedure pass a value back into a variable using the `Set return value` command.

```omnis
;STARTUP/10 {Calling Procedure}
;------------------------------
Call procedure STARTUP/20 (LNUMBER,LDATE+1) {Called}
with return value LDATE
OK Message {Date from return is [LDATE]}

;STARTUP/20 {Called}
;-------------------
Parameter LPNUM (Number 0 dp)
Parameter LPDATE (Short Date 1980..2079)
OK Message {Date from calling procedure is [LPDATE], number is [LPNUM]}
Set return value LPDATE+12
```

## Quitting Procedures

The `Quit` command and its variants quit various levels of Omnis:

- **Quit procedure** - quits the current procedure with flag true or false
- **Quit to enter data** - quits the procedures on the stack until it finds an executing `Enter data` or `Import data` command
- **Quit all procedures** - quits the application, but leaves Omnis running
- **Quit all if canceled** - quits all procedures if you press Cancel
- **Quit Omnis** - exits the application and Omnis

## Clearing the Procedure Stack

You can also clear the procedure stack with the `Clear procedure stack` command, which does the same thing as the debugger menu **Stack >> Clear Procedure Stack** command (see Debugging the Application); it removes all the procedures except for the current one. If you follow `Clear procedure stack` with `Quit procedure`, it has the same effect as `Quit all procedures`.

## Performance and Recursion Notes

> **Note:** You can optimize program speed, if you call a procedure in the same format, by using the syntax `Call procedure n` rather than `Call procedure name/n`, where "name" is the name of the format. This eliminates a format lookup.

> **Warning:** A procedure can call itself. If you do this kind of recursion, you must be careful to understand how the process terminates; if it becomes an infinite loop, Omnis will exhaust its procedure stack and crash, usually without any warning.