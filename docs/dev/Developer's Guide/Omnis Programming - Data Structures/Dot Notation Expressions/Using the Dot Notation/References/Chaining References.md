# Chaining References

It is also possible to set up a reference to a reference:

```omnis
Local variable LREF (Item Reference)

Calculate LREF as InvoiceTotal
; Where InvoiceTotal is a reference
; defined in a previous example
```

There is no limit to the chain of reference items. In each case the dot notation expression refers to the ultimate item at the end of the chain.

**Note:** The exception to this rule is the `Set reference` command, which always sets the reference of the specified variable and ignores any chains that the variable may already be part of:

```omnis
Format variable REF1 (Item reference)
Format variable REF2 (Item reference)

Set reference REF1 to $cwind.$objs.FIELD1
Set reference REF2 to REF1
```

You can only use a reference as long as the object to which it refers still exists. If you set a reference to a local variable, then leave the procedure, the reference no longer exists and will give you a runtime error.