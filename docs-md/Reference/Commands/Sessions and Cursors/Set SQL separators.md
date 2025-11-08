Set SQL separators

All

Platform:
Parameters:
Syntax:

Reversible:

YES
Thousand and/or Decimal separator type

Flag affected:

NO

Set SQL separators {[thousand-separator][/decimal-separator]}

This command sets the thousand and decimal separators for numbers that are sent to a remote server. You
can set the separators in this way for each session. Different characters must be used for each separator type.
To enter a decimal separator only use the syntax /decimal-separator. The separators revert back to their
default when the session is closed.

Most SQL servers use English/American numeric separators, that is, commas representing the thousand
separator and a period representing the decimal separator. When using European numeric separators, that
is, periods representing the thousand separator and a comma representing the decimal separator, there will
be a mismatch between numbers sent to the server and what the server expects. This command allows you
set the SQL separators and remedy the mismatch.
Set SQL separators {,/.}
; that is, set separators to comma/period which an
; English/American server expects

