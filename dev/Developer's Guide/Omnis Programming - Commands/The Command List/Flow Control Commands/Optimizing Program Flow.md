# Optimizing Program Flow

If there is one place to look carefully at optimization, it is in the area of the control of program flow. Loops magnify a small problem into a large one entirely dependent on the number of iterations at runtime, and other program flow commands can use a lot of unnecessary time to get the same result as a simpler command.

The following tips can help you optimize your procedures.

## Use For Instead of While or Repeat

Use the `For` command instead of the equivalent `While` or `Repeat` commands. `For` has a fixed iteration, while the other commands test conditions. By eliminating the expression evaluation, you can save time in a long loop.

## Use Switch Instead of If/Else

Use the `Switch` command instead of equivalent `If`/`Else` commands where possible. Arrange both the `Case` commands within a `Switch` and the several `If` and `Else if` commands so that the conditions that occur most frequently come first.

## Exit Procedures Early

Use the `Quit procedure` command to break out of a procedure as early as possible after making a decision to do so. This can be a tradeoff with understandability for long procedures because you have multiple exits from the procedure. However, if falling through to the bottom of the procedure involves several more checks, or even just scanning through a large block of code, you can substantially improve performance by adding the `Quit procedure` higher up in the code.

## Avoid Non-Executing Commands in Loops

Avoid using commands that don't actually execute within a loop. For example, don't declare variables inside the loop, and don't put comments inside the loop.