Call procedure 30 {CallMe}
Procedure 30
-----------------------------
Other parameters are optional
Parameter REF (Item reference) = #L1.$ref

In this example no parameter has been passed, so the parameter REF will be set to point to #L1. The
calculation must be a valid reference calculation, as used in the Set reference command.

For all other parameter data types the initial value will have no effect if the parameter has been passed by
the calling procedure. If the parameter is optional and has not been passed, the parameter variable is
calculated to the initial value.

Clearing format variables and Initial values
The command Clear format variables and related commands will set the format variables to their initial
values and not to "empty" if the variable has an initial value. Their is no equivalent command for Library
and Local variables. The command still clears all memory associated with the format variables, and a
format variable is only set to its initial value the next time it is used.

(cid:83)(cid:32) When modifying the initial value calculation while debugging, the variable’s value will be

reset to the new initial value.

