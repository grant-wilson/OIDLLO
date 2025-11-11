# System Properties

## Mouse Cursor

The current mouse cursor icon (`$ccursor`)

## Omnis Window Drawing Area

You can get the width and height of the main Omnis window drawing area:

- The current width of the Omnis drawing area in pixels (`$width`)
- The current height of the Omnis drawing area in pixels (`$height`)

# Group Object Type

The group object type represents the dot notation groups, attributes that contain lists of objects. A group is a collection of Omnis objects and has a set of operations that let you manipulate the individual items in the group. The group has no properties of its own, just methods.

## Navigation and Search Methods

- `$first` and `$next` return the first and next items in the group
- `$findname` returns the first item it finds in the group with a specified name
- `$findident` finds the first item in the group with a specified identifier

## Count Method

- `$count` returns the number of items in the group

## Modification Methods

- `$add`, `$addbefore`, and `$addafter` each insert a new item into the group
- `$remove` removes a specified item from the group

## List Operations

- `$makelist` copies the group items into a list
- `$appendlist` adds the group items to the end of an already existing list
- `$insertlist` inserts the group items into the specified list at the specified line (line 1 if the line number is less than 0)

## Group Methods Reference

| Method | Description |
|--------|-------------|
| `$add` | Insert a new item into the group |
| `$addbefore` | Insert a new item before a specified item |
| `$addafter` | Insert a new item after a specified item |
| `$appendlist` | Add group items to the end of a list |
| `$count` | Return the number of items in the group |
| `$findident` | Find the first item with a specified identifier |
| `$findname` | Find the first item with a specified name |
| `$first` | Return the first item in the group |
| `$insertlist` | Insert group items into a list at a specified line |
| `$next` | Return the next item in the group |
| `$makelist` | Copy group items into a list |
| `$remove` | Remove a specified item from the group |