Clear list

Platform:
Parameters:
Syntax:

All

Reversible:
¤ All lists

Clear list [(All lists)]

YES

Flag affected:

NO

This command clears all the lines in the current list and frees the memory they occupied. It does not alter
the definition of the list. If Clear list is used as part of a reversible command block, the lines will be
reloaded when the procedure finishes. The list is only reloaded if it occupies 50,000 bytes of storage or less.
1. Procedure 1
--------------
Set current list #L1
OK message {Line count starts at [#LN]}
Call procedure 2
OK message {Line count is back at [#LN]}

2. Procedure 2
--------------
Begin reversible block

Clear list
OK message {Line count is around [#LN]}

End reversible block

The All Lists option only clears lists #L1 to #L8. Other "named" lists are not cleared by this command. See
Define list, Build list from file.

