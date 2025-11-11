# Open Tool Group

## Notation

```omnis
[$root.]$prefs.$toolbar.TOOLBAR.$groups.Attribute
```

## Description

An open tool group is a group of tool bar controls (buttons, droplists, and so on) currently displayed in a tool bar or floating tool palette. `$groups` is an attribute of the tool bar and has all the standard attributes together with the following.

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$name` | NO | Name of the tool group; this becomes the title of the floating tool palette |
| `$visible` | YES | True if the tool group is visible |
| `$allowdrag` | YES | True if the tool group can be dragged |
| `$controls` | NO | Group of tool group controls; spacers, buttons, etc. |
| `$isfloating` | NO | True if the toolgroup is floating, that is, it is currently a tearoff window |
| `$toolowner` | NO | Toolbar the toolgroup belongs to: `kTopToolbar`, `kBottomToolbar`, `kLeftToolbar`, or `kRightToolbar` |