While flag true

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

None

While flag true

This command starts a While–End While loop which continues while the flag is true. While the condition is
true, a command or a series of commands is executed until the condition becomes false, at which time the
first command after the closing End While command is executed. A loop which begins with a While
command must terminate with an End While, otherwise an error occurs.
While ...

While ...

[User commands]

End While

End While

In the following example, the loop continues until the Next (Exact match) command fails to find a match.
Find on CODE (Exact match) {BR01}
Calculate #1 as 0
While flag true

Calculate #1 as #1 +CBAL
Next (Exact match)

End While

