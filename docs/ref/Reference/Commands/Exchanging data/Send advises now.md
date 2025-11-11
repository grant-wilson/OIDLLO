# Send advises now

DDE command for Omnis as server. This command advises the client applications of all the field values for all the fields for which Advise requests have been received. The values are taken from the current record buffer (CRB).

**Platform:** Windows

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Send advises now
```

## Description

This command is used in DDE (Dynamic Data Exchange) operations when Omnis acts as a server. When executed, it sends the current values of all fields that have active Advise requests to the connected client applications. The field values are retrieved from the current record buffer.

## Example

```omnis
Set main file {FCUST}
Find on CUSTOMER (Exact match) {#S1}
Send advises now
```