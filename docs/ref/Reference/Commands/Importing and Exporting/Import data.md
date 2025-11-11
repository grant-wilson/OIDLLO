# Import data

The `Import data` command reads the next data item into the entry fields on the top window.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Import data
```

## Description

This command is used to import data from a file or port. Once an import file or port is selected and a `Prepare for import` command is issued, `Import data` reads data into the current record buffer for each visible entry field on the top window in field number order.

If a record is successfully read from the file or port, Omnis sets the flag. An error occurs if the import file or port is closed or if there is no open window. The flag is set after reading a record.

After the import has completed, this command should be followed by an `End import` command and the appropriate command `Close import file` or `Close port`.

The data is not written to disk until the `Update files` command is executed.

Display fields, buttons, and list fields are ignored. Display fields which are local to an entry field are calculated. Check calculations and the Unique index and Negatives allowed attributes are ignored. Upper case conversion is carried out. Automatic finds are performed; the record is cleared if the exact match find fails.

All formats, except for One field per line, have a record-based structure where each individual record can be identified. For these formats, if there are fewer entry fields than import fields, the excess import fields are ignored. If there are more entry fields than import fields, the excess entry fields are left blank.

The One field per line format has a structure where each individual record cannot be identified. For this format, it is important to ensure that the number of entry fields matches the number of import fields for each record.

`Import data` can also be used with a control procedure. See `Set window control procedure`.

## Examples

```omnis
Open window WIMPORT
; Set control procedure (optional)
Set port name {2 (Printer port)}
Set port parameters {1200,n,7,2}
Prepare for import from port {DIF}
While flag true
    Prepare for insert
    Import data
    Update files if flag set
End While
End import
Close port
```