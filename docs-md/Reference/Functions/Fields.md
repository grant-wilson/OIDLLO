Fields
fld()
nam()
fld()

fld(string1[,string2]...)
Returns the value of the field name given by concatenating or combining one or more string
values. For example, if the current values of the fields RATE1 and RATE2 are 10 and 15
respectively, then
fld('RATE','1')  ;; returns 10
fld('RATE','2')  ;; returns 15

nam()

nam(fieldname)
Returns the name of a field as a string; fieldname must be a field name or variable, not a constant
or an expression. For example, nam(CCODE) returns the string 'CCODE'. This is a way of
comparing a field name with #EN which does not require changes to the calculations when the
field is renamed.
If (#EM=3) & (#EN = nam(CCODE))

