# Send to publisher

Publishes report output as a tab-delimited edition suitable for use in graph plotting and spreadsheet applications.

**Platform:** macOS

**Parameters:** Edition name (optional, default is "Omnis Report")

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Send to publisher [{edition-name}]
```

This command publishes the report output as a tab-delimited edition. The default edition is named "Omnis Report". The data is suitable for use in graph plotting and spreadsheet applications. 

If you change the name of the edition by adding a parameter to the command, the current report edition is canceled. You may have only one report edition in use.

If `Send to publisher` is used in a reversible command block, the command is reversed when the procedure containing the block terminates, that is, the report destination reverts to its former setting. The flag is set if the command is successful and cleared if System 7 is not running.

## Examples

```omnis
Begin reversible block
  Set report name RSALES
  Send to publisher {SALES}
End reversible block

If flag false
  OK message {System 7 is not running, report canceled}
  Quit procedure (flag clear)
End If

Print report
```