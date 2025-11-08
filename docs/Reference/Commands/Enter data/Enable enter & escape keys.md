Enable enter & escape keys

Platform:
Parameters:
Syntax:

All

Reversible:

YES

Flag affected:

NO

None

Enable enter & escape keys

This command enables the Enter and the Escape (or Cmnd-period on the Macintosh) keys. It reverses the
action of the Disable enter & escape keys command.

In some libraries where the user may accidentally press Enter and terminate enter data mode, it is useful to
disable the Enter key. In the following example, a procedure behind the last entry field on the window is
used to enable the Enter key.
; last field on the window
If #BEFORE

Enable enter & escape keys

End If

