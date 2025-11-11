q Field name

if optional and you have not passed in an argument, Omnis does not assign an initial value; this lets you
initialize incoming fields or variables

q Other

if optional and you have not passed in an argument, Omnis assigns an initial value; otherwise, Omnis
does not initialize the parameter

(cid:73)(cid:32) If the parameter is an Item reference with an initializer, the calculation must evaluate to a
valid reference.  Also, the type must be the same; if you initialize a list variable, you must
supply a list.

Deleting and Renaming Variables
This section applies only to variables you define:  local, format and library variables.  When you declare a
variable in a procedure, the token for the variable exists and any procedure can refer to it.  Deleting the line
that declares the variable has no effect on this token, since other lines may refer to it, so the variable
continues to exist.

To remove the variable you must delete all references to the variable, including the line that declares it, and
then use the option in the procedure editor Modify menu called Remove unused variables.  This option
tells Omnis to search through the format for all local and format variables that are not used and remove
them.  If you hold down the Shift key as you select the option, Omnis searches the whole library for unused
library variables.

