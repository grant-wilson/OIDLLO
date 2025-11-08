Disable relational finds

Platform:
Parameters:
Syntax:

All

Reversible:

YES

Flag affected:

NO

None

Disable relational finds

This command reverses the action of the Enable relational finds command. The default situation is
reinstated, that is, the main file and its connected parent files are joined using the Omnis connection.
Set main file {INVOICES}
Enable relational finds {CUSTOMERS, INVOICES}
Set search as calculation {C_CODE = INVC_CODE}
Set sort field INVNUMBER
Find first (Use search, use sort)
Repeat

; process invoices
Next

Until flag false
Disable relational finds

See Enable relational finds.

