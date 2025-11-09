# Set current session

This command creates or switches to a named SQL session, allowing multiple simultaneous connections to different remote databases and multiple simultaneous select tables.

**Platform:** All

**Parameters:** SQL session name (optional)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Set current session [{session-name}]
```

## Description

This command creates a session with the specified session name. If the named session already exists, it becomes the current session. Session names can be up to 15 characters long and are case-insensitive.

If the session name is left blank or a SQL command is sent before a `Set current session` command is encountered, a default session called `CHANNEL_1` is automatically created and made the current session.

The first use of `Set current session` with a particular name creates the session which becomes the current session. All successive commands are sent to that session until another `Set current session` command is issued. Each session has its own select table, import file, error status, and other properties. There is no limit to the number of sessions which can exist at one time, apart from the limits imposed by available memory and other resources.

## Examples

```omnis
Set current session {Session_O}
Start session {ORACLE}
Set database version {ORACLE5}
Set current session {Session_S}
Start session {SQLSERVE}

Set current session {Session_O}
; Now log on to ORACLE and so on
```