# Clear format variables

Clears any format variables used within the format and frees the memory allocated for them.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Clear format variables
```

## Description

This command clears any format variables used within the format and clears the memory used for the format variables. `Clear format variables` is placed in a procedure within the format for which you want to clear variables.

A format variable is initialized to empty or its initial value the first time it is referenced and then remains allocated until the format variables for its format are cleared. The format variables for all formats are cleared when the library file is closed.

## Examples

```omnis
Calculate FVAR1 as 'First value'
Clear format variables
OK message {FVAR1 is now '[FVAR1]'}
; FVAR1 is now empty
```