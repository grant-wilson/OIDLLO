# Server specific keyword

Sends a server-specific keyword to the current DA Module to support server-specific functionality that cannot be accessed via SQL scripts.

**Platform:** All

**Parameters:** `{server-keyword}`

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Server specific keyword {server-keyword}
```

## Description

This command sends a server-specific keyword to the current DA Module. This mechanism is used to support server-specific functionality which cannot be accessed via SQL scripts.

At the time of writing, the Sybase error and message handling keywords are supported. For example:

```omnis
Server specific keyword {<SQLMESSAGE>MSQL/99}
```

This causes the DA Module to call Omnis procedure `MSQL/99` each time a message is returned by SQLServer.

Similarly:

```omnis
Server specific keyword {<SQLERROR>MSQL/100}
```

This calls procedure `MSQL/100` each time an error is returned.