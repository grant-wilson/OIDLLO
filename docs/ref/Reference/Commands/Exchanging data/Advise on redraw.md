# Advise on redraw

Controls when Omnis is permitted to send requested advice messages to the client program during DDE interactions where Omnis acts as a server.

**Platform:** Windows only

**Parameters:**
- `Accept` (optional) - Enables advise on redraw when specified

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Advise on redraw [(Accept)]
```

## Description

This is a DDE command used when Omnis operates as a server. It determines when Omnis is permitted to send requested advice messages to the client program. When Advise requests have been received from a client, the `Set server mode` command determines when Omnis is permitted to send field values that have changed.

In addition to the `Set server mode` options, three commands allow you to toggle individual options on or off:
- `Advise on Find/next/previous`
- `Advise on OK`
- `Advise on redraw`

`Advise on redraw` allows this particular option to be controlled independently without affecting the other two options.

## Examples

```omnis
Advise on redraw (Accept)    ;; Enable advise on redraw
Advise on redraw             ;; Disable advise on redraw
```