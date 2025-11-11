# Error Handlers and Actions

When you enter a command, Omnis automatically checks its syntax. When you run the command in a procedure, you can get a runtime error—an error in processing rather than a syntax error. Fatal errors either display a message and stop procedure execution or open the debugger at the offending command.

## Triggering Custom Errors

You can cause a fatal error to occur with the `Signal error` command, which takes an error number and text as its argument. This lets you define your own errors but still use the standard Omnis error handler mechanism.

## System Error Variables

In addition, Omnis maintains two global system variables `#ERRCODE` and `#ERRTEXT` that report error conditions and warnings to your procedures:

- **Fatal errors**: Set `#ERRCODE` to a positive number greater than 100,000
- **Warnings**: Set `#ERRCODE` to a positive number less than 100,000

## Creating Error Handlers

You can trap the errors and warnings by creating a procedure to test for the various values of `#ERRCODE` and control the way Omnis deals with them; this is called an error handler. 

The `Load error handler` command takes the menu name/number of the procedure and an optional error code range as its parameters:

```omnis
Load error handler MERRORS/100
; No range means that all warnings and errors
; will be passed to procedure 100 of menu MERRORS
```

Once you install it, Omnis calls the error handler when an error occurs in the specified range. Please refer to the Omnis Reference manual for a detailed description of the `Load error handler` command and examples of its use.