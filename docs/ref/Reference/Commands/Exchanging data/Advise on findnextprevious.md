# Advise on find/next/previous

DDE command for Omnis as server. This command determines when Omnis is permitted to send requested advise messages to the client program regarding find, next, and previous operations.

**Platform:** Windows

**Parameters:**
- `Accept` (optional) - Toggles the advise option on

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Advise on find/next/previous [(Accept)]
```

## Description

When Advise requests have been received from a client, the `Set server mode` command determines when Omnis is permitted to send field values that have changed. In addition to the `Set server mode` options, three commands allow you to toggle individual options on or off:

- `Advise on Find/next/previous`
- `Advise on OK`
- `Advise on Redraw`

`Advise on Find/next/previous` allows this particular option to be controlled without affecting the other two options.

## Examples

```omnis
Advise on Find/next/previous (Accept)
```