# Disable relational finds

Reverses the action of `Enable relational finds` and reinstates the default situation where the main file and its connected parent files are joined using the Omnis connection.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Disable relational finds
```

## Description

This command reverses the action of the `Enable relational finds` command. The default situation is reinstated, that is, the main file and its connected parent files are joined using the Omnis connection.

## Example

```omnis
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
```

## See also

- `Enable relational finds`