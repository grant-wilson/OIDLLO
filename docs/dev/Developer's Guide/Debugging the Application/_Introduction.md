# Debugging the Application

Debugging is the art of removing defects from your software. Any programming process results in faults. Some systems seem to be premised on the thought that no one will ever need to remove faults from their code. Omnis, on the other hand, gives you a solid tool for handling this part of the life cycle: debugging.

## Overview

The Omnis debugger lets you monitor your program in a variety of ways that help you to see what it is doing:

- Running, tracing, and stepping through procedures
- Inspecting the procedure stack
- Setting breakpoints
- Logging execution of procedure lines and field values
- Viewing and altering fields and variables
- Programming with debugger commands

> **Note:** When no breakpoints have been set, the debugger slows down procedure execution by about five percent. This reduces to around two percent if you disable the Stop key and button. Setting breakpoints slows down processing a bit more. When the Design menu is not available, the debugger has no effect on performance.

## The Debugger Interface

The debugger is an enhanced form of the procedure editor that includes some additional buttons and menus and a status line that displays error messages. It displays a margin in the procedure pane that shows you the go point and any breakpoints with letters to the left of the procedure lines.

You can right-click/option-click in this margin to pull down a menu that duplicates several of the debugger menu items: **Breakpoint**, **One-time Breakpoint**, **Go Point**, **From Line**, and **To Line** (see below).

No matter what library is the current design library and what format is the source of your call to the current procedure, the debugger always displays the code from the executing procedure.