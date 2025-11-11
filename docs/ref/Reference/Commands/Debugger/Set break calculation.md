# Set break calculation

This command stops procedure execution when a specified calculation evaluates to true. The calculation is associated with a field name that serves as a label for the breakpoint within Omnis.

**Platform:** All

**Parameters:**
- `field-name` - A field name used to label the breakpoint
- `calculation` - A calculation expression that triggers the break when evaluating to true (all non-zero values are considered true)

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Set break calculation on field-name {calculation}
```

The `Set break calculation` command is used in conjunction with the Field menu command `Set break on calculation {field-name}`. The field specified in the command does not need to be used within the calculation itself; it simply acts as a label to identify the breakpoint within Omnis.

When a breakpoint is triggered, a procedure design window opens with the current procedure loaded and the breakpoint command highlighted. You can examine field values by right-clicking on the field in Windows or Option-clicking on the Macintosh, or step through the remaining procedure.

Setting up calculated breakpoints significantly slows down procedure execution and should be used sparingly. If the Design menu is unavailable (such as when using a runtime version of Omnis) or if the "Disable debugger procedure commands" option is checked in the debugger settings, this command does nothing.

## Examples

```omnis
Field menu command: Set break on calculation {#S1}
Set break calculation on #S1 {sys(131)<<>>0}

Field menu command: Set break on calculation {#F}
Set break calculation on #F {#F=0}
; This monitors for flag false
```