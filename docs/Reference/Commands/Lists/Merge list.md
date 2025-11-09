# Merge list

Merges lines from a specified list onto the end of the current list.

**Platform:** All

**Parameters:**
- List name or number
- Clear list (optional)
- Use search (optional)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Merge list list-name [([Clear list][,Use search])]
```

## Description

This command merges lines from the specified list onto the end of the current list (a list previously specified as the current list). Once the list reaches its maximum size, the command finishes and clears the flag.

Omnis does not check that the same fields are stored in the two lists (which they should be). If the same fields are not present, data is not transferred.

If the `Clear list` option is specified, the current list is initially cleared and defined to hold the same fields as the specified list. This is the same as copying a list.

If the `Use search` option is specified, only lines matching the search format are merged into the current list. All lines match if there is no current search format.

## Examples

In the following example, list `#L1` is merged into the current list, that is, list `#L2`:

```omnis
Set current list #L2
Set search name SRCH001
Merge list #L1 (Clear list,Use search)
If flag true
  Sort list
Else
  OK message {merge list failed #LN=[#LN]}
End If
```