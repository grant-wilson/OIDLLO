# Clear list

Clears all lines in the current list and frees the memory they occupied, without altering the list definition.

**Platform:** All

**Parameters:** 
- `All lists` (optional) - Clears lists #L1 to #L8

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Clear list [(All lists)]
```

## Description

This command clears all the lines in the current list and frees the memory they occupied. It does not alter the definition of the list. 

If `Clear list` is used as part of a reversible command block, the lines will be reloaded when the procedure finishes. The list is only reloaded if it occupies 50,000 bytes of storage or less.

The `All Lists` option only clears lists #L1 to #L8. Other "named" lists are not cleared by this command.

## Examples

**Procedure 1:**
```omnis
Set current list #L1
OK message {Line count starts at [#LN]}
Call procedure 2
OK message {Line count is back at [#LN]}
```

**Procedure 2:**
```omnis
Begin reversible block

Clear list
OK message {Line count is around [#LN]}

End reversible block
```

## See also

- `Define list`
- `Build list from file`