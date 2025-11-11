# Tool Group Control

## Notation

```omnis
[$root.$libs.LIBRARYNAME.]$formats.FORMATNAME.$toolgroup.$controls.Attribute
```

## Description

A tool group control is a button or droplist control that belongs to a tool group. `$controls` is an attribute of the tool group and has all the standard attributes together with the following.

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$iconid` | YES | Icon id from the icon data file; buttons only |
| `$controltype` | YES | Control type: `kToolSpacer`, `kDroplist`, `kToolCommandButton`, `kToolToggleButton`, or `kToolGroupButton` |
| `$controltext` | YES | Text associated with the control |
| `$controlcallproc` | YES | Procedure associated with the control |
| `$controllist` | YES | Name of the list displayed in the droplist control |
| `$controllistcalc` | YES | Calculation behind the list for a droplist control |
| `$controlinitdisable` | YES | True if the control is initially disabled |
| `$controlinittrue` | YES | True if the control is initially true, that is, pressed for a button or dropped for a droplist |
| `$controlinitchoice` | YES | Initial radio button in a group of radio buttons, `kToolGroupButton`; there is no error checking for two within the same group |
| `$controlwidth` | YES | Width of the control; droplists only |