# Error Handling

Because one Omnis command's action can generate multiple errors or messages, there is an issue relating to which of these gets stored in `sys(131)` and `sys(132)`, which can report only one code and string per action.

Whenever the server reports an error or a message to the DAM, it uses the following rules:

## Severity-Based Error Storage

Every error and message has a severity code, so the DAM stores an error or a message only if its severity is greater than or equal to the one already stored (if any).

Errors and messages use slightly different severity scales (1-11, and 0, 11-24, respectively), so the DAM treats all messages as if they were between severity 5 and 6 on the error handling scale. The ranking, from least to most important is:

1. Severity 1–5 errors
2. Severity 11–24 messages
3. Severity 6–11 errors

The `sys()` functions never report messages with a severity of 0 (informational messages, including ones produced with the Transact-SQL `print` command); these functions also never report the Open Client generated error of severity 5 (20018 on Mac, 10007 on Windows) that indicates a message just arrived.

## System Functions

`sys(131)` contains the `ErrorNumber`, `OSErrorNumber`, or `MessageNumber` code, depending on the rules above.

`sys(132)` contains the severity value, followed by a colon, followed by one of three things: the `MessageString` for a message, the `ErrorString` for an error, or the `OSErrorString` followed by a colon and then the `ErrorString` for an OS error.

> **Note:** Each time you call the DAM, it clears the information in `sys(131)` and `sys(132)` so that it doesn't cause errors from one action to be associated with a later one.

> **Note:** You should be aware that the errors reported by the error handler have codes and messages that differ, sometimes, between the Macintosh and Windows SQL Server clients.

## Custom Error and Message Handlers

Instead of relying on this limited capability, you can declare error or message handlers in Omnis to capture all the relevant information directly from the DAM. The DAM invokes these handlers as soon as it receives notification of the error or message from the SQL Server Open Client. Because of this, the DAM usually calls them while you are waiting for a SQL command to return in Omnis. For example, you might issue a `Logon to host` command, and the DAM might call your message handler multiple times before returning from the command.

> **Note:** An exception is severity 0 messages; sometimes the server does not report these until you are finished fetching rows from the select table.

### Message Handler Example

Here is a handler that reports all messages directly to the user:

```omnis
Parameter SessionName (Character)
Parameter MessageNumber (Long Integer)
Parameter MessageState (Long Integer)
Parameter Severity (Long Integer)
Parameter MessageString (Character)
Parameter ServerName (Character)
Parameter ProcedureName (Character)
Parameter LineNumber (Long Integer)

Ok message {con(Message: ",MessageString," (Code=", MessageNumber,")
(Severity=",Severity,")")}
```

You can then set this procedure (W_Tours/429, say) as the error handler for your session:

```omnis
Set hostname {myserver}
Set username {me}
Set password {secret}
Server specific keyword { <SetMessageHandler> W_Tours/429 }
Logon to host
```

When you log on, your application greets you with an OK box declaring:

```
Message: Changed database context to 'mydatabase'. (Code=5701)
(Severity=0)
```

> **Tip:** You can implement a wide variety of things in an error or message handler. You might choose to report severe errors to the user, or to set flags to cause your library to behave differently based on certain codes from the server. Other things you might want to do would be to store all incoming messages in an error log that you can review at any time in your application. Since you can install and remove handlers at any time, you might want to turn on your handlers in particularly tricky parts of your code. Alternately, you can set up separate handlers for each session and have them report their messages in different ways appropriate for each session's role in the library.

> **Note:** There is a limit of 250 bytes when the DAM calls the handler. If the combination of parameters is too long, then the DAM may truncate the message or oserror and dberror text. If truncation occurs, then the text ends with an asterisk (*).

## Timeout Error Handling

The SQL Server error handler is unusual in that you can return a code in one particular instance. If and only if the error is a timeout error (20003 on the Macintosh, 10024 under Windows) for a statement, then you can return one of two values:

- Return a value of 2 to continue waiting
- Return a value of 1 to cancel the operation

> **Warning:** The effect of returning a 1 varies between the Windows and Macintosh Open Client. You will probably never want to return a value of 1. On the Macintosh, this causes Open Client to kill the dbprocess, thus terminating your connection to the SQL Server. On Windows, this merely cancels the action and discards the results.

The DAM uses the hash variable `#1` when it retrieves this return code error from Omnis. Therefore, you must refrain from using `#1` while in the error handler.

Establishing a timeout with the server-specific keyword `<SETTIMEOUT>` can be useful, therefore, because you can use the errors to let the user know that a long query is, in fact, doing something; but using it to kill the query is more problematic.

## Handler Best Practices

> **Note:** If you place breakpoints of any sort in a handler procedure, then when Omnis encounters the breakpoint, it will clear the stack and clear the procedure's variables.

> **Warning:** You should not do too much in a handler. If you have work that involves adding scores of things to lists or calling dozens of other procedures, it is usually best to set a flag while in the handler then do this work after you return in the main flow of your library. Omnis can get confused if the handler gets too complex due to the complexity of handling a call back from the DAM while it is, itself, waiting for the DAM to return.