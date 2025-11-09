# Set batch size

Sets the number of rows read into the local buffer by each `Fetch next row` command.

**Platform:** All

**Parameters:** Number of rows

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Set batch size {number}
```

## Description

Following a SQL Select statement, rows of data are held on the server ready for the client. With some servers, it is possible to adjust the number of rows transferred to the client so network efficiency can be maximized.

The `Fetch next row` command transfers the first row of data to the client and reads it into the CRB. The next `Fetch next row` reads the next row from the local buffer and no network traffic is generated.

The batch size can be set high for small record sizes, and low for large record sizes. Optimal values depend on the size of data packets used by the network. Sybase servers generally perform their own batching of rows and do not need tuning.

At the time of writing, Oracle, SequeLink, and DAL DA Modules all support `Set batch size`.

## Examples

```omnis
Set batch size {50}
Perform SQL {Select * from AUTHORS}
Fetch next row
While flag true  ;; process rows
  Fetch next row
End While
OK message {[sys(135)] rows processed}
```