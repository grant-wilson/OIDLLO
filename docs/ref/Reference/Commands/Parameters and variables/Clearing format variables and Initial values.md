# Call procedure

The `Call procedure` command executes a specified procedure and optionally passes parameters to it. When calling a procedure with parameters, you can pass values or use optional parameters with initial values.

**Platform:** All

**Parameters:** 
- Procedure identifier (number or name)
- Optional parameter list in curly braces

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Call procedure {ProcedureName}
Call procedure ProcedureNumber {ProcedureName}
```

## Parameter Handling

When calling a procedure, parameters can be optional. If a parameter is not passed by the calling procedure, the parameter variable is initialized to its defined initial value.

### Reference Parameters

For parameters with datatype REF (Item reference), you can specify an initial value using the format:

```omnis
Parameter REF (Item reference) = #L1.$ref
```

In this example, if no parameter has been passed, the parameter `REF` will be set to point to `#L1`. The calculation must be a valid reference calculation, as used in the `Set reference` command.

For all other parameter data types, the initial value will have no effect if the parameter has been passed by the calling procedure. If the parameter is optional and has not been passed, the parameter variable is calculated to the initial value.

## Clearing Format Variables and Initial Values

The `Clear format variables` command and related commands will set format variables to their initial values rather than to "empty" if the variable has an initial value. There is no equivalent command for Library and Local variables. The command still clears all memory associated with the format variables, and a format variable is only set to its initial value the next time it is used.

> **Note:** When modifying the initial value calculation while debugging, the variable's value will be reset to the new initial value.

## Example

```omnis
Call procedure 30 {CallMe}
```

This calls procedure number 30. If procedure 30 has optional parameters with initial values defined, those parameters will be initialized accordingly if not passed.