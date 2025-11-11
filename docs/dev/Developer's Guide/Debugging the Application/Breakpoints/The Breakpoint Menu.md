# Breakpoints

A breakpoint is a marker on a procedure line. When the debugger reaches that line, it stops execution ("breaks") and makes that line the go point. When you put a breakpoint on a line, a "B" appears in the left margin next to the line.

A one-time breakpoint is a breakpoint that the debugger removes immediately after you break on it. The letter in the margin is a lower-case "b" for a one-time breakpoint.

> **Note:** When you close a library, you lose all breakpoints in procedures in that library. You can use the `Breakpoint` command in a procedure (see below) to set permanent breakpoints.

## The Breakpoint Menu

The Breakpoint menu lets you create and clear breakpoints:

- **Breakpoint** – sets a full breakpoint at the current line
- **One-time Breakpoint** – sets a one-time breakpoint at the current line
- **Clear Breakpoints** – clears all the breakpoints
- **Clear Field Breakpoints** – clears all the field change breakpoints, calculation breakpoints, and min and max settings (see below)