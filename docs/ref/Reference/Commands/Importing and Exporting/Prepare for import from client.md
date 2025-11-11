# Prepare for import from client

Prepares to import records from a DDE client application in a specified data format.

**Platform:** Windows

**Parameters:**
- `data-format` - The format of the data to be imported

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Prepare for import from client {data-format}
```

## Data format

The `data-format` parameter must be one of the following:
- Dif
- Sylk
- dBase
- Lotus
- Delimited (commas)
- Delimited (tabs)
- One field per line
- Omnis data transfer

## Description

This command prepares to import records from the DDE client in the specified data format. It is a DDE command with Omnis acting as the server. The data referred to in subsequent `Import data` commands are imported from the DDE client. 

A single DDE Poke message received from the client contains a complete record. As each field is received, it is read into the fields in the top window in field order.

If the imported record contains more fields than there are in the window, the extra ones are ignored. Conversely, if there are too few fields in the imported record, the extra fields in the window are left blank.

## Examples

```omnis
Open window W_import_data
Prepare for import from client {Delimited (tabs)}
While flag true
    Prepare for insert
    Import data
    Update files if flag set
End While
End import
```

## See also

Prepare for import from file