# Group Attributes

## Notation

```omnis
[notation.]GROUP.Attribute
```

## Overview

A group is a special type of object that groups related items. The notation `[notation.]GROUP.Attribute` is valid for any group item.

For example, `$root.$winds.$count` returns the number of open windows, whereas `$reports.REPORTNAME.$head.$sorts.$count` returns the number of sort fields for the specified report.

The `$cando` attribute is false for objects other than group items, although you can use group attributes against other objects without raising an error.

## Adding and Removing Items

The attributes `$add` and `$remove` add and remove items from a group; the result depends on the group itself. For example, if you add a window to the `$winds` group, Omnis opens the window.

The expression `[notation.]GROUP.$add.$desc` gives the parameters you must supply to add a new item to the group. For example, `$topwind.$objs.$add.$desc` returns:

```omnis
$add(type,top,left,height,width,invisible,disabled) or
$add(object) adds a new field or object to the window
```

This tells you the parameters you need to add an item to the `$objs` group for the topmost open window.

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$first` | NO | Returns the first item in the group |
| `$next` | NO | `$next(item)` returns the next item in the group |
| `$findname` | NO | `$findname(name)` returns a named item from within the group |
| `$findident` | NO | `$findident(ident)` returns the item with the specified unique numeric identifier from within the group |
| `$add` | NO | `$add(type,top,left,height,width,invisible,disabled)` inserts new item into group |
| `$addbefore` | NO | `$addbefore(item)` inserts a new item into the group just before item1 |
| `$addafter` | NO | `$addafter(item)` inserts a new item into the group just after item1 |
| `$remove` | NO | `$remove(item)` deletes the item from the item group |
| `$makelist` | NO | `$makelist(col1[,col2]...)` lists the members of a group, for example, `$constants.$makelist($ref.$name,$ref.$desc)` creates a list of constant names and descriptions |
| `$appendlist` | NO | `$appendlist(list,col1[,col2]...)` appends a group to the specified list |
| `$count` | NO | `$count()` returns the number of items in the group |
| `$insertlist` | NO | `$insertlist(list,line,col1[,col2]...)` inserts a group into the specified list at the specified line |