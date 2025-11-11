# Error Handling and Event Processing

## Set Error Action Commands

There are several commands prefixed with `SEA`, which stands for Set Error Action. Using these commands, you can tell Omnis what to do after an error:

### SEA continue execution

Continues procedure execution at the command following the command that signaled the error. If the error handling routine has not altered them, `#ERRCODE` and `#ERRTEXT` are available to the command.

### SEA report fatal error

If the debugger is available, it displays the offending command in the procedure window and the error message in the debugger status line.

### SEA repeat command

Repeats the command that caused the error.

> **Warning:** Repeating a command should be done with care, since it is easy to put Omnis into an endless loop. If the error has a side effect, it may not be possible to repeat the command. If an "Out of memory" condition occurs, it may be possible to clear some lists to free up enough memory to repeat the command successfully.

## Event Handling

Chapter 1 discussed Omnis events and their place in the Omnis user interface. This section goes into some detail on how the Omnis event loop works and how you can use several different Omnis commands to program the event loop to do what you need to do.