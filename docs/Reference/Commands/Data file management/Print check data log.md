# Print check data log

This command prints the current contents of the check data log to the current report destination. There is no need for the log to be open.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Print check data log
```

## Example

```omnis
Check data (Check indexes)
If flag true
   Print check data log
Else
   OK message {Check data works only if one user is logged onto the data file}
End If
```

## See also

- `Check data`