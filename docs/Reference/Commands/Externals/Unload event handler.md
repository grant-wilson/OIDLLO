# Unload event handler

Unloads a specified event handler or all event handlers from memory.

**Platform:** All

**Parameters:**
- Routine name or File name/routine name
- Parameters list

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Unload event handler [file-name/]routine-name [(parameter1[,parameter2]...)]
```

This command unloads the specified event handler or, if no handler is specified, all event handlers. If none exists, no action is taken. An event handler is always unloaded when the library is closed or when the program quits.

**See also:** `Load event handler`