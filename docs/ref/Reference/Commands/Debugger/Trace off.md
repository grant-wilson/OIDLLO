# Trace off

This command turns off trace mode at a point in a procedure.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Trace off
```

When `Trace off` is executed in your code, it disables trace mode from that point forward in the procedure. This is useful when you want to step through specific sections of code in the debugger while allowing other sections to execute normally without tracing.

See `Trace on` for more information about trace mode and using the debugger.

## Examples

```omnis
Trace on
; This bit of code is dodgy
Trace off
; This bit works
```

## See also
- Trace on