# Format variable

Sets up a variable that is "visible" to all procedures within the menu or window format in which it is declared.

**Platform:** All

**Parameters:**
- Variable name
- Field type, including Max Length for Character and National only
- Initial value or calculation (optional)

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Format variable variable-name (field-type) [= initial-value]
```

## Description

This command sets up a variable that is "visible" to the procedures within the menu or window format in which it is declared. An error occurs if an attempt is made to define the same format variable twice within a single procedure, but duplicate format variable definitions in different procedures are assumed to refer to the same variable. The variable will have the type specified by the definition most recently entered, and all the definitions for that variable will be changed to this data type.

A format variable is initialized as empty or set to its initial value the first time it is referenced and remains allocated until the format variables for its format are cleared. The format variables for all formats are cleared when the library file is closed. 

The format variables for a format are also cleared when a `Clear format variables` command is executed by a procedure within that format, but if the variables have been defined with an initial value they return to their initial values. When the `Clear format variables when closed` command has been executed by a procedure within a format, the format variables for that format will be cleared whenever it is closed (if it is a window format) or removed from the menu bar (if it is a menu format). Again, if the variables have been defined with an initial value they return to their initial values.

## Examples

```omnis
; 12. Update Accounts
Format variable F_DATE (Date DmY) = '12,12,93'
Format variable F_AMNT (Number 2 dp) = rnd(#1,2)
Format variable F_NUM (Short Number 0 dp)
Format variable F_LIST (List) = #L1
OK message {[F_DATE], [F_AMNT], [F_NUM]}
Calculate G_AMNT as G_AMNT+F_AMNT
Set current list F_LIST
Add line to list
```