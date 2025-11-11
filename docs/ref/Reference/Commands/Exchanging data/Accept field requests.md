# Accept field requests

Enables or disables responses to field value requests issued by a DDE client application when Omnis acts as a server.

**Platform:** Windows only

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Accept field requests [(Accept)]
```

## Description

This DDE command controls whether Omnis, acting as a server, responds to field value requests from client applications. With the `Accept` option selected, Omnis will respond to a Request message specifying a valid field name by sending the field value to the client program. 

Values are taken from the current record buffer. Values are only sent when Omnis is in enter data mode or when no procedures are running.

## See also

- `Accept advise requests`
- `Accept commands`