# Open Tool Group Control

## Notation

```omnis
[$root.]$prefs.$toolbar.TOOLBAR.$groups.GROUPNAME.$controls.CONTROLNAME.Attribute
```

An open tool group control is a button or droplist control that belongs to an open tool group. `$controls` is an attribute of the tool group and has all the standard attributes together with the following.

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$enabled` | YES | true if the control is enabled |
| `$iconid` | YES | icon id from the icon data file; buttons only |
| `$state` | YES | true if the control is down; buttons only |
| `$controltype` | NO | toolgroup control type: kToolSpacer, kDroplist, kToolCommandButton, kToolToggleButton, or kToolGroupButton |
| `$controlpos` | NO | position of the control within the toolgroup |
| `$controltext` | YES | text associated with the control |
| `$controlcallproc` | YES | procedure associated with the control |
| `$controllist` | YES | name of the list displayed in the droplist control |
| `$controllistcalc` | YES | calculation behind the list for a droplist control |