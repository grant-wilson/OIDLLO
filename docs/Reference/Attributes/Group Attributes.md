# Group Attributes

Group attributes provide access to collections of related items in Omnis Studio. A group is a special type of object that organizes related elements, such as open windows, report fields, or window objects.

## Syntax

```omnis
[notation.]GROUP.Attribute
```

## Description

The `GROUP.Attribute` notation is valid for any group item. For example, `$root.$winds.$count` returns the number of open windows, while `$reports.REPORTNAME.$head.$sorts.$count` returns the number of sort fields for the specified report.

The `$cando` attribute returns false for objects other than group items, although you can use group attributes against other objects without raising an error.

The `$add` and `$remove` attributes add and remove items from a group; the result depends on the group itself. For example, if you add a window to the `$winds` group, Omnis opens the window.

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$first` | NO | Returns the first item in the group |
| `$next` | NO | Returns the next item in the group. Syntax: `$next(item)` |
| `$findname` | NO | Returns a named item from within the group. Syntax: `$findname(name)` |
| `$findident` | NO | Returns the item with the specified unique numeric identifier from within the group. Syntax: `$findident(ident)` |
| `$add` | NO | Inserts a new item into the group. Syntax: `$add(type,top,left,height,width,invisible,disabled)` |
| `$addbefore` | NO | Inserts a new item into the group just before the specified item. Syntax: `$addbefore(item)` |
| `$addafter` | NO | Inserts a new item into the group just after the specified item. Syntax: `$addafter(item)` |
| `$remove` | NO | Deletes the specified item from the group. Syntax: `$remove(item)` |
| `$makelist` | NO | Lists the members of a group into a new list. Syntax: `$makelist(col1[,col2]...)` |
| `$appendlist` | NO | Appends group members to the specified list. Syntax: `$appendlist(list,col1[,col2]...)` |
| `$insertlist` | NO | Inserts group members into the specified list at the specified line. Syntax: `$insertlist(list,line,col1[,col2]...)` |
| `$count` | NO | Returns the number of items in the group. Syntax: `$count()` |

## Examples

```omnis
; Get the number of open windows
Do $root.$winds.$count Returns lWindowCount

; Get the number of sort fields for a report
Do $reports.REPORTNAME.$head.$sorts.$count Returns lSortCount

; Add an object to the topmost window
Do $topwind.$objs.$add(kField,10,10,20,100,kFalse,kFalse)

; Create a list of constant names and descriptions
Do $constants.$makelist($ref.$name,$ref.$desc) Returns lConstantList

; Iterate through a group
Do $topwind.$objs.$first Returns lFirstObj
Do $topwind.$objs.$next(lFirstObj) Returns lNextObj

; Find a named item in a group
Do $topwind.$objs.$findname('MyField') Returns lFieldRef
```

## Notes

### Getting Add Parameters

To discover the parameters required to add an item to a group, use the `$add.$desc` attribute:

```omnis
Do [notation.]GROUP.$add.$desc Returns lDescription
```

For example:

```omnis
Do $topwind.$objs.$add.$desc Returns lAddDesc
; Returns: "$add(type,top,left,height,width,invisible,disabled) or 
; $add(object) adds a new field or object to the window"
```

This describes the parameters needed to add an item to the `$objs` group for the topmost open window.