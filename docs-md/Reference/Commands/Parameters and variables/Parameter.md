Parameter

Platform:
Parameters:

All

Syntax:

Reversible:

NO

Flag affected:

NO

Variable name
Field type, including Max Length for Character and National only
Initial value or calculation
Parameter variable-name (field-type) [= initial-value]

This command sets up a local parameter variable to hold a value passed from the calling procedure. The
Parameter command has the additional field type Field name as well as the other data types. The parameters
listed in the calling procedure are assigned to the parameter variables in the order they are set up, as
follows:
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
; Number =24'
Passing by Reference
You can pass a reference to a field by using the special parameter variable type "Field name".  A parameter
with the Field name type must have a valid field name in the corresponding position of the calling
procedure's parameter list (if not, a runtime error is generated).  Once the field name parameter variable is
set up, references to the parameter is the same as using the field whose name is passed, for example
Calling procedure
-----------------
Call procedure 61 (INV_DATE)
OK message {INV_DATE=[INV_DATE] should now be 12-12-90}
Called procedure 61
-------------------
Parameter P_DATE (Field name)
Calculate P_DATE as '12,12,90'

Using the %1..%9 Notation
You can also refer to the parameter values without declaring parameters with the Parameter command.  The
first nine parameters can always be referred to by using the notation %1, %2 .. %9 or %%1, %%2 ..  %%9
where the latter set refers to string representations.  %0 is used to hold the number of parameters passed.
Using this "lazy" notation, the first example becomes

Calling procedure
-----------------
Call procedure 60 (I_DATE,I_AMNT,I_NUMBER)
Called Procedure 60
-------------------
OK message {[%%1], [%2], [%3]}

See also Other parameters are optional.

