# Set SQL script

Sets the SQL statement buffer by loading a string from a specified field or variable.

**Platform:** All

**Parameters:** Field name or variable

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Set SQL script {field-name|variable}
```

This command takes a string held in a specified field and loads it into the SQL buffer. It provides direct access to the SQL statement buffer. The field can be any Omnis character field or variable. The field value can include square bracket notation and indirect square bracket notation.

Carriage returns are converted to spaces before being sent to the remote database. `Set SQL script` will clear the flag and leave the SQL buffer unaltered if the text contains square bracket notation with invalid field names or calculations.

## Examples

```omnis
Calculate #S1 as 'Insert publishers (pub_name,pub_id) values (@[NAME],@[ID])'
Set SQL script {#S1}
If flag false
    OK message {Error loading SQL buffer with [#S1]}
    Quit procedure
End If
Execute SQL script
; Handle errors from server
```