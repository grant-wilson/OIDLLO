# Calculate Command Performance

The `Calculate` command contains an option, `redraw field`. If there are more than two or three `Calculate` commands in a procedure, you should use the `Redraw window` command instead of the options on the individual `Calculate` commands to get the best performance out of your window.

# Omnis Functions

See the Omnis Reference for a complete list of Omnis functions. In expressions, Omnis functions appear as the function name followed by a pair of parentheses enclosing the arguments to the function. The function returns its result, substituting the result into the expression in place of the function reference. Calling a function does not change the Omnis flag.

# Square Bracket Notation

You can use a special notation in strings to have Omnis expand an expression into the string. If you surround the expression with square brackets, Omnis evaluates the expression when you use the string. You can use this in all sorts of ways, including the technique of putting data into SQL statements described in Chapter 6.

You can use square bracket notation, in addition to within string literals, wherever you can specify a single field name:

- Command field name parameters (`Find` or `Set current list`, for example)
- A window or report field name box
- A field name within a `Calculate` command