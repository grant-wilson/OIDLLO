# Tool Group

**Notation**

```omnis
[$root.$libs.LIBRARYNAME.]$formats.FORMATNAME.$toolgroup.Attribute
```

A tool group is a group of toolbar controls (buttons, droplists, and so on). `$toolgroup` is an attribute of a window or menu format and has all the standard attributes together with the following specific attributes.

## Attributes

| Attribute | Can assign | Description |
|-----------|------------|-------------|
| `$groupname` | YES | Name of the tool group |
| `$initialtoolbar` | YES | Toolbar into which you initially install the toolgroup |
| `$allowdrag` | YES | True if you can drag toolgroup out of the toolbar |
| `$controls` | NO | Group of tool group controls; spacers, buttons, and so on |