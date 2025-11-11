# Set top window title

Sets the title for the top window on screen.

**Platform:** All

**Parameters:** 
- `window-title` (optional) - The text to display as the window title. Square bracket notation can be used within the window title.

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Set top window title [{window-title}]
```

This command specifies the title for the top window. Square bracket notation can be used within the window title to include dynamic content. 

The top window title is cleared if the `window-title` parameter is left blank or evaluates to an empty string. The title reverts to the normal title if the window is closed and re-opened. 

An error occurs if there is no top window.

If the command is used within a reversible block, the title reverts to its normal value when the procedure is terminated.

## Examples

```omnis
Open window WACCOUNTS
Yes/No message {Do journals?}
If flag true
   Set top window title {'Journals for [#D]'}
Else
   Set top window title {'Invoices'}
End If
```