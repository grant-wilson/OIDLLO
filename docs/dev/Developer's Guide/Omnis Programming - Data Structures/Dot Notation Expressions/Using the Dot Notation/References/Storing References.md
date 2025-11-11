# Comparing References

```omnis
End If

If $root.$cformat.$fvars.vname=vname
   OK message {Items match}
End If
```

The first example returns true if both notations `$root.$cformat.$fvars.vname` and `vname` describe the same variable; the second returns true if the values of `$root.$cformat.$fvars.vname` and `vname` are the same. If there were a local variable called `vname`, the first would return false, and the second might or might not return true depending on whether the values of the format variable and local variable were the same.

# Storing References

Because "item reference" is a standard data type, you can store a reference in any variable or file format field. Once you do this, you can use the reference instead of the notation string. However, you cannot use `Calculate` to assign a reference; you must use the `Set reference` command to store a reference to an item in a reference variable.

When you are working with the attributes of an object on a window, it often makes code easier to read if you store the reference to a field in the initialization procedure, for example:

```omnis
Format variable InvoiceTotal (Item reference)

Set reference InvoiceTotal to $cwind.$objs.TOTAL
```

The window control procedure for that window can now test the value of the field and alter the characteristics of the total: