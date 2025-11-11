# Local variable

Defines a variable that is only visible within the procedure in which it was created.

**Platform:** All

**Parameters:**
- Variable name
- Field type, including Max Length for Character and National only
- Initial value or calculation

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Local variable variable-name (field-type) [= initial-value]
```

This command sets up a variable that is "visible" only within the procedure in which it was created. The variable name must be a valid Omnis field name and unique among the variables and parameters for that procedure. Note that you can have two local variables with the same name if they "belong" to different procedures; renaming one will not rename the other.

## Using the % Notation

Local variables can be created "on the fly" without using the `Local variable` command. A reference to a variable which starts with `%` or `%%` causes a local variable to be set up. If the variable name starts with `%%`, then the field has variable length character type, otherwise the field has floating decimal number type. As a special case, if the `%` field name is first entered (not first executed) as the list name for a `Set current list` command, the field is given list type. You can use a `Local variable` command to override the default type for a `%` variable.

## Examples

**Basic local variable declarations:**

```omnis
Local variable L_DATE (Short date 1900) = '12,12,93'
Local variable L_AMNT (Number 0 dp) = rnd(#1,2)
Local variable L_NUM (Short Number 0 dp)
Local variable L_LIST (List) = #L1
OK message {[L_DATE], [L_AMNT], [L_NUM]}
Calculate G_AMNT as G_AMNT+L_AMNT
Set current list L_LIST
Add line to list
```

**Using % notation:**

```omnis
Calculate %L_NUM as 0
OK message {[%%L_DATE], [%L_AMNT], [%L_NUM]}
Calculate %%L_DATE as '12,12,93'
; %%L_DATE is defined first as a string
Calculate %L_AMNT as rnd(#1,2)
Calculate G_AMNT as G_AMNT+%L_AMNT
Local variable %%L_DATE (Date D m Y)
; Now %%L_DATE is redefined as a date
```