# Cancel event recipient

Cancels the specified Apple event recipient.

**Platform:** macOS

**Parameters:**
- `recipient-tag` - The tag identifying the event recipient to cancel

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Cancel event recipient {recipient-tag}
```

This command cancels the specified Apple event recipient. The recipient must have been previously established using the `Set event recipient` command.

## Examples

```omnis
Set event recipient {Microsoft Excel}
; do something...
Yes/No message {Do you want to keep Excel?}
If flag false
   Cancel event recipient {Microsoft Excel}
Else
   ; continue...
End If
```

## See also

`Set event recipient`