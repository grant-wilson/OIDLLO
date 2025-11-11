# Set timer procedure

Sets a procedure to be called at regular intervals while waiting for keyboard input.

**Platform:** All

**Parameters:**
- Interval in seconds (must be an integer, e.g., 300 sec)
- Number or name/number of procedure

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Set timer procedure (interval sec) [format-name/]number [{procedure-name}]
```

This command calls the specified procedure at regular intervals while waiting for a keyboard input. Omnis can only execute a timer procedure if all windows are closed or if the top Omnis window is part of your library and not a format design screen. Possible uses for this command include automatic telephone dialing, regular checks for electronic mail, and so on.

The command specifies the timer procedure and the interval in seconds between calls to the timer procedure. This interval can be between 1 and 30,000 in the form `(n sec)` where n is the number of seconds. Omnis will start the next timer procedure when the procedure which is currently executing finishes. Timer procedures cannot operate in real time as Omnis will not execute a timer procedure while another procedure is running or when an OK or Yes/No message is displayed on the screen.

The timer procedure should not contain a `Quit all procedures` command as this will terminate any `Enter data` commands which are running. However, it can contain `Quit to enter data`. You can also use an `Enter data` command inside a timer procedure. If you do so and you do not clear the timer procedure, then the timer procedure continues to be active while Omnis carries out the `Enter data` part of the timer procedure.

This command can be used in a reversible command block, in which case the effect of the command is reversed when the executing procedure terminates, that is, the timer procedure is cleared.

## Examples

```omnis
1. MENU
-------
Set timer procedure (60 sec) MENU/10 {Timer}
OK message {Now play the minute waltz!}

10. Timer
---------
OK message {Timer procedure triggered once only}
Clear timer procedure
```