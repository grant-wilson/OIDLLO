# Remove Unused Variables

Deleting variable commands does not automatically remove the variables themselves. This means that the Field names window will still sometimes show variables which are no longer defined or used. The Remove Unused Variables option in the Modify menu examines all the procedures (and fields for a window) for references to local and format variables, and removes all variables which are no longer defined or used.

**Platform:** All

Note that if a variable is not defined and only used with the `fld()` function, it will be removed.

It is possible to store a reference to a variable which still exists after the variable itself no longer exists. For example, if the current list is a local variable and the procedure containing the local variable terminates, the current list is set to a non-existent variable.

## See also

- Field names window
- `fld()` function
- Local variables
- Format variables