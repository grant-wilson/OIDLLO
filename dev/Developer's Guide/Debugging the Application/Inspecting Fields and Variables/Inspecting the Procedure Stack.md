# Inspecting the Procedure Stack

## Understanding the Procedure Stack

A stack is a list of things that you can access in a last-in, first-out manner. When you call a procedure, Omnis pushes the current procedure onto its stack of executing procedures. The debugger adds each new procedure to the **Stack** menu. The top-most menu item is the latest procedure, the one below it called it, and so on. When a procedure returns, Omnis removes the top item and goes to the calling procedure (popping the stack).

## Navigating the Stack

You can examine the procedures on the stack by selecting the name of the one you want to see. You can also move up and down the stack with the **Stack** menu items **Move Up Stack** and **Move Down Stack**.

If you select a procedure in a different format while holding down the Shift key, the debugger opens a new procedure design window.

## Stack Execution Flow

When you stop in a procedure with a breakpoint, an error, a step, or an explicit stop, Omnis sets the go point to the next command and saves the stack. It marks the commands in the procedures on the stack that will execute when you return to that procedure with an "R".

> **Note:** As a special case, when you execute a control procedure, the R is placed following the `Enter data` command, but execution does not return here until the control procedure returns `#OK` or `#CANCEL`.

A procedure can appear more than once in the procedure stack with a completely different set of local variables.

## Running to Return

The **Debug >> To Return** menu item runs or traces the procedure from the go point or current line until it returns control to the procedure that called it. If the only procedure on the stack is the current procedure, this option is grayed out.

## Clearing the Procedure Stack

There are times when you may want to throw away the current stack and start over. For example, if you follow a problem to its conclusion and everything freezes up, you can restart by clearing the stack. You do this with the **Stack >> Clear Procedure Stack** menu item. This also grays out the **To Return** menu item.