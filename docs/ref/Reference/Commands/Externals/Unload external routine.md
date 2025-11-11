# Unload external routine

Unloads a specified external code routine from memory.

**Platform:** All

**Parameters:**
- Routine name or File name/routine name
- Parameters list

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Unload external routine [file-name/]routine-name [(parameter1[,parameter2]...)]
```

This command unloads the specified external code from memory. If the routine is not already loaded or if it is not found, then the flag is cleared and no action takes place. If no external routine is specified, all externals are unloaded. All loaded external routines are automatically unloaded when the library is closed or when the program quits.

**Examples:**

```omnis
Unload external routine {mathslib/sqroot}
```

**See also:** Load external routine