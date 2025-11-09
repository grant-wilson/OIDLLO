# Unload error handler

Removes a previously loaded error handler from the current session.

**Platform:** All

**Parameters:** Number or name/number (of custom menu procedure)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Unload error handler [menu-name/]number [{procedure-name}]
```

This command unloads the specified error handler. A procedure is taken as its parameter. If there are multiple error handlers at that procedure, they are all unloaded. The flag is set if an error handler is successfully unloaded.

See `Load error handler` for more information about error handlers.

## Examples

```omnis
Unload error handler STARTUP/100
Load error handler STARTUP/101
```