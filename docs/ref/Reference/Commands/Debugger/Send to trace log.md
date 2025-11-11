# Send to trace log

Sends a specified line of text to the trace log.

**Platform:** All

**Parameters:** Text

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Send to trace log {Text}
```

This command sends a specified line of text to the trace log. The text can contain square bracket notation.

## Examples

```omnis
Send to trace log {Value of CLIENT field is [CLIENT]}
```

## See also

Trace on, Trace off