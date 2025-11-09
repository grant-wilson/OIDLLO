# Open Tool Bar

## Notation

```omnis
[$root.]$prefs.$toolbar.TOOLBAR.Attribute
```

## Description

A tool bar is a member of the `$toolbar` group and has all the standard attributes together with the following. A tool bar is an area at the top, bottom, left-side, or right-side of the screen into which you can install tool groups. The constants `kTopToolbar`, `kBottomToolbar`, `kLeftToolbar`, and `kRightToolbar` let you refer to the four tool bars.

## Attributes

| Attribute | Can assign | Description |
|-----------|------------|-------------|
| `$visible` | YES | true if the tool bar is visible |
| `$allowdrop` | YES | true if the tool bar lets you drop tool groups onto it |
| `$groups` | NO | tool groups currently installed in the tool bar |
| `$showtext` | YES | true if the tool bar allows text in the tool group controls |