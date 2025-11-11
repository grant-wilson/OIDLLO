# Switch Command Best Practices

It is a good idea to use the `Switch` command only for expressions for which you know all the possible values. You should always have one `Case` statement for each possible value and a `Default` statement that handles any other value. In any case, it is good programming practice to always have a `Default` statement.

## Escaping from Loops

For Windows, the Ctrl-Break key combination is the "quit all procedures" key. On the Macintosh, the equivalent is Cmd-period. When Omnis performs any repetitive task such as building a list, printing a report, or executing a `Repeat`/`While` loop, it tests for Ctrl-Break/Cmd-period periodically. For `Repeat`/`While` loops, Omnis carries out the test at the end of each pass through the loop.

### Controlled Exit with Cancel Button

To create a more controlled exit for the finished library, you can turn off the "end of loop" test and provide the user with a working message with a Cancel button. When the Cancel button is visible on the screen, pressing the Escape key or Cmd-period is the equivalent to clicking Cancel:

```omnis
Disable cancel test at loops

Calculate #1 as 1

Repeat

Working message (Cancel box) {Repeat loop...}

If canceled

Yes/No message {Do you want to escape?}

If flag true

Quit all procedures

End If

End If

Calculate #1 as #1+1

Until #1>200
```

The `If` command detects the Cancel event and exits from the application gracefully. To turn on testing for a break, you can use the `Enable cancel test at loops` command.

### Breaking Out of Loops

The `Break to end of loop` command lets you jump out of a loop without having to quit the procedure, and the `Until break` provides an exit condition which you can fully control:

```omnis
Repeat

Working message (Cancel box) {Repeat loop...}

If canceled

Yes/No message {Are you sure you want to break out?}

If flag true

Break to end of loop

End If

End If

Until break

OK message {Loop has ended}
```

Clearly, if you have not disabled the cancel test at loops, a Ctrl-Break/Cmd-period terminates all procedures and does not execute the OK message.

### Quit All If Canceled

Having turned off the automatic cancel test at loops, you can still cause a `Quit all procedures` when canceled:

```omnis
Disable cancel test at loops

Calculate #1 as 1

Calculate #2 as 1

Repeat

Repeat

Working message (Cancel box) {Inner repeat loop}

Calculate #2 as #2+1

Until #2>12

Calculate #2 as 1

Working message (Cancel box) {Outer repeat loop...}

Quit all if canceled

Calculate #1 as #1+1

Until #1>20
```

If the user selects Cancel in the outer loop, the procedure quits, but from the inner loop there is no escape.