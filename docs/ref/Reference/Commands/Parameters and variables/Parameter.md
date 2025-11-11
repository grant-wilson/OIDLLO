# Parameter

Declares a local parameter variable to receive values passed from a calling procedure.

**Platform:** All

**Parameters:**
- Variable name - Name for the parameter variable
- Field type - Data type, including Max Length for Character and National only
- Initial value - Optional initial value or calculation

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```
Parameter variable-name (field-type) [= initial-value]
```

## Description

This command sets up a local parameter variable to hold a value passed from the calling procedure. The `Parameter` command supports the Field name type in addition to the standard data types. Parameters listed in the calling procedure are assigned to parameter variables in the order they are declared.

## Passing by Reference

You can pass a reference to a field by using the special parameter variable type "Field name". A parameter with the Field name type must have a valid field name in the corresponding position of the calling procedure's parameter list, otherwise a runtime error is generated. Once the field name parameter variable is set up, references to the parameter are the same as using the field whose name is passed.

## Using the %1..%9 Notation

You can refer to parameter values without declaring parameters with the `Parameter` command. The first nine parameters can be referenced using the notation `%1`, `%2` .. `%9` or `%%1`, `%%2` .. `%%9`, where the latter set refers to string representations. `%0` holds the number of parameters passed. Other parameters are optional.

## Examples

**Basic parameter usage:**
```omnis
Calling procedure
-----------------
Calculate I_NUMBER as 24
Calculate I_AMNT as 23.23
Calculate I_DATE as '8 23 93'
Call procedure 60 (I_DATE,I_AMNT,I_NUMBER)

Called procedure 60
-------------------
Parameter PARAM_DATE (Short date 1990)
Parameter PARAM_AMNT (Number 2 dp)
Parameter PARAM_NUM (Short number 0 dp)
OK message {Date=[PARAM_DATE],
Amount=[PARAM_AMNT], Number=[PARAM_NUM]}

; Displays: 'Date=8 23 93, Amount=23.23,
; Number=24'
```

**Passing by reference:**
```omnis
Calling procedure
-----------------
Call procedure 61 (INV_DATE)
OK message {INV_DATE=[INV_DATE] should now be 12-12-90}

Called procedure 61
-------------------
Parameter P_DATE (Field name)
Calculate P_DATE as '12,12,90'
```

**Using %1..%9 notation:**
```omnis
Calling procedure
-----------------
Call procedure 60 (I_DATE,I_AMNT,I_NUMBER)

Called Procedure 60
-------------------
OK message {[%%1], [%2], [%3]}
```