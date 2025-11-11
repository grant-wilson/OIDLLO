# Redraw windows

Redraws the top window or all open windows to display the current contents of the Client Record Buffer (CRB) correctly.

**Platform:** All

**Parameters:**
- `All windows` (optional) - When specified, redraws all open windows instead of just the top window

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Redraw windows [(All windows)]
```

This command redraws the top window so that the contents of the CRB are displayed correctly. Omnis redraws all the fields either in the top window or in all the open windows if the `All windows` option is chosen. If there are no open windows, the command does nothing.

As Omnis rarely redraws a window automatically, you must use the `Redraw windows` command to display changes made to a record. For example, issue a `Redraw windows` command immediately before an `Enter data` command to reflect initial values.

Fields are redrawn automatically as the cursor enters each field.

## Examples

```omnis
Open window W_INVOICES
Call procedure 20 {Calculate initial values}
Redraw windows
Enter data
```

## See also

Redraw named fields, Redraw numbered fields, Calculate