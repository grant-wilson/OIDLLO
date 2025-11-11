# Accept field values

Accepts field values from a DDE client application via POKE messages when Omnis acts as a DDE server.

**Platform:** Windows

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Accept field values [(Accept)]
```

## Description

This DDE command controls whether Omnis can receive data from a client application via a DDE POKE message. When the `Accept` option is selected, Omnis will respond to a POKE message that specifies a valid field or variable name by setting the value of that field to the value transmitted by the client program.

Values are stored in the current record buffer. If the relevant field is displayed on the top window, that window is redrawn automatically.

Field values are only accepted when Omnis is in one of the following states:
- Enter data mode
- Prompted find mode
- When no procedures are running

All DDE conversations are terminated when the Omnis library is deselected using the Open Library menu option.

## See also

- Accept advise requests (Accept)