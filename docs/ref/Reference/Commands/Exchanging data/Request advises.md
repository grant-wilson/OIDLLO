# Request advises

Sends a request to a DDE server asking to be advised of any changes made to a specified data item. This is a DDE command where Omnis acts as the client.

**Platform:** Windows

**Parameters:**
- `field-name` - The Omnis field name
- `server-data-item-name` - The server data item name (can contain square bracket notation)

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Request advises field-name {server-data-item-name}
```

## Description

This command sends a request to the server asking to be advised of any changes made to a specified data item. An error occurs if the channel is not open. 

Whenever Omnis is advised of a change in field value, that value is automatically changed, providing your library is in enter data mode.

The flag is set if the command is successful.

A control procedure can be used to detect the arrival of data from the server using the `#SENT` system variable.

## Examples

```omnis
Request advises C_COMPANY {C_COMPANY}
Request advises C_ADDRESS {C_ADDRESS}
Prepare for insert
Enter data
Update files if flag set
```