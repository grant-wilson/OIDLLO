# SNA remain on current field

This command throws away the current event being processed before it has time to be executed and remains on the current field.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
SNA remain on current field
```

## Description

The `SNA remain on current field` command allows you to validate data entered in a field and prevent the user from leaving the field if the data is invalid. When executed, it discards the current event before it completes, forcing the user to remain on the current field and re-enter the data.

This is particularly useful for field-level validation where you need to ensure data meets specific criteria before allowing the user to proceed to the next field.

## Examples

A typical field procedure for validation:

```omnis
If #AFTER
  If CODE>100
    OK message {Invalid code please re-enter}
    SNA remain on current field
  End If
End If
```