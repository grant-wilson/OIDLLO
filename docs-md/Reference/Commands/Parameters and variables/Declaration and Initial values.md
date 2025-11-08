Declaration and Initial values
Parameter, Local, Format, and Library variables can have an initial value (number, literal string, field,
variable, or calculation) but their subsequent behavior will depend on their data type. The initial value is set
the first time the variable is used. All variables are initialized to "empty" when created or declared, that is,
when you enter the command in the procedure editor. The declaration is in effect throughout the procedure,
format, or library regardless of the variables' position. A variable can be used before the command defining
the variable is executed. For example, the following will work:
Calculate FVAR as 'JKHGHJG'
Format variable FVAR (Character)

For format variables, a variable defined in any procedure in a format (even one which is never executed) is
available to all procedures in that format. If you change the name of a variable, all references to that
variable are also changed. All the available variables are shown in the Field names window.

Library, Format and Local variables

The initial value for Library, Format and Local variables is set the first time the variable is used. This
means that initial value calculations can contain other variables which in turn have their own initial value
calculation. For example
Library variable LIBVAR (Character  10) = "Hello"
Format variable FORMVAR (Character  12) = "Peter"
Local variable LOCVAR1 (Character  100) = con(LIBVAR," ",FORMVAR,LOCVAR2)
Local variable LOCVAR2 (Short integer  (0 to 255)) = 1
Calculate #S1 as LOCVAR1

#S1 will be calculated to the text "Hello Peter1" regardless of the order of declaration. However, using two
variables in initial values which are dependent on each other will result in one or more of the variables
evaluating to empty. For example
Local variable LOCAL1 (Character  10) = LOCAL2
Local variable LOCAL2 (Character  10) = LOCAL1
Calculate #S1 as LOCAL2

Parameter variables

Parameter variables can also have initial value calculations, but their behavior will depend on their data
type. If the data type is Field name and the parameter is optional (using Other parameters are optional) and
no field has been passed by the calling procedure, the initial value calculation will have no effect. If a field
has been passed, the field passed by the calling procedure is calculated to the initial value. For example
Call procedure 30 (#1) {CallMe}
30. Call Me
-----------
Other parameters are optional
Parameter FIELD (Field name) = 999
; #1 passed by the calling procedure is initialized to 999

However, if the data type of a parameter variable is Item reference, the behavior is the reverse of the
Fieldname data type. If the item reference has been passed, the initial value will have no effect, but if the
parameter is optional and no item reference has been passed, the Item reference parameter is calculated to
the initial value. For example

