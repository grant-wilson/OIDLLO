; Comment

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

Message (comment text)

; [comment-text]

This command adds a comment to a procedure. Comments have no effect during procedure execution.
Omnis prefixes comment messages with a semicolon ";". When entering a procedure, the Comment
command can be selected from the command list by typing a semicolon.

Lines in a procedure can be turned into comments by selecting them with the mouse and using the
Comment Selected Lines option from the Modify menu. Alternatively, Ctrl/Cmnd-; comments an existing
procedure line; Ctrl/Cmnd-' turns the comment into a command (if the syntax is valid).

In-line comments can be added to all procedure commands. These are entered at the bottom of the
procedure editor screen and are prefixed by two semicolons ";;".
13. Comments
------------
; variable delay set by #2
;
; adjust Until calculation to suit computer speed if required
Calculate #1 as 1     ;; this is an in-line comment
Repeat

Calculate #1 as #1+1

Until #1>=(#2*10)

