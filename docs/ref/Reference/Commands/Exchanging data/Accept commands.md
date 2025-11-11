# Accept commands

A DDE command that controls whether Omnis, acting as a server, will accept commands from client programs.

**Platform:** Windows

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Accept commands [(Accept)]
```

When `Accept commands` is in force, Omnis will respond to a DDE EXECUTE message by attempting to execute a command string sent by the client program. This allows client applications to remotely control Omnis through DDE (Dynamic Data Exchange).

All DDE conversations are automatically terminated when the Omnis library is deselected by the Open Library menu option.

## See also
- Accept advise requests (Accept)