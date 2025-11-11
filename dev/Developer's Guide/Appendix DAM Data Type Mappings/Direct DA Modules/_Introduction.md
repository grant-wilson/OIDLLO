# Appendix: DAM Data Type Mappings

Each DA Module in Omnis maps Omnis data to server data and vice versa. The DA Module makes assumptions about the way Omnis data types correspond to server data types. This appendix presents tables showing how each DA Module maps Omnis data types to server data types and vice versa.

## Mapping Direction

### Omnis to Server
When mapping from Omnis to the server, the table shows the Omnis data type and the data type that `createnames` will create on the server (the server data type).

### Server to Omnis
When mapping from the server to Omnis, the table shows the server data types, the data type returned from the `Describe table (column)` command (the describe Omnis data type), and the Omnis type in a file format created by `Make file format from table` (the file format Omnis data type).

## Direct DA Modules

Direct DA Modules map Omnis data types to a single server DBMS. There is one table for the Omnis-to-Server type mapping and one table for the Server-to-Omnis type mapping.

> **Note:** The Omnis DA module does not map data types, as it directly supports the Omnis data types.