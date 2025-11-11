# Creating and Deleting Objects

You can use the notation to create and destroy objects at runtime by adding and removing them from the various groups in the object tree. For example, to add an entry field to the top window:

```omnis
Format variable My_Ref (Item reference)

Calculate My_Ref as $topwind.$objs.$add(kEntry, 85, 100, 20, 100, 0, 0)
```

You can find the specific parameters to the `$add` method for an open window detail in the Omnis Reference manual. You can then use the reference `My_Ref` to set the attributes of the field.

> **Note:** You must execute a Store window command to save objects such as this entry field; otherwise, they will vanish from the window when you close it. See the discussion of the Open Window object type in the attribute tree section above.

## References

Omnis stores the notation for each item you refer to as an internal code or token, a number that uniquely defines that item. This unique code is called a reference and has the "item reference" data type. A reference behaves like a C++ reference; it is essentially an alias for the object to which it refers.

You can rename the format or change any attribute and the reference stays the same. In particular, you can test two objects for identity (that is, being the same object exactly) by comparing references, since the two references will have the same token value:

```omnis
If $root.$cformat.$fvars.vname.$ref=vname.$ref
    OK message {Items match}
```