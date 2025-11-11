# Test data with search format

This command tests the record in the CRB against the current search format. It sets the flag if the record passes the test or if there is no current search format. If the data does not fit the current search format, the flag is cleared.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Test data with search format
```

## Description

`Test data with search format` uses the current search as the condition of the test which has been set using the command `Set search name` or `Set search as calculation`.

## Examples

```omnis
Local variable CODE (Character 10000000)
Calculate CODE as 'RT'
Set search as calculation {len(CODE)>2}
Test data with search format
If flag false
    OK message {Test failed, [CODE] invalid}
End If
```

## See also

`Set search as calculation`, `Set search name`