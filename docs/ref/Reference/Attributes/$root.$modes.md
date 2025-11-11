# $root.$modes

**Notation**

```omnis
[$root.]$modes.Attribute
```

Where:
- `Attribute` - an Omnis modes attribute

The Omnis modes are contained in the `$root.$modes` group. An Omnis mode is an object that controls the behavior of the Omnis system. For example, the `$disableenter` object is used to enable or disable the Enter and Escape keys during data entry. Many of the Omnis modes take a true or false value and can be set appropriately to change the mode. Other objects in the `$modes` group report the current main file, the current list, and so on.

## Attributes

| Attribute | Can assign | Description |
|-----------|------------|-------------|
| `$libopen` | NO | true if Omnis is in the "library open" state, that is, a library is open and the Design menu is enabled |
| `$nocanceltest` | YES | true if Disable cancel test at loops is enabled |
| `$disableenter` | YES | true if Disable Enter and Escape keys is enabled |
| `$nowait` | YES | true if Do not wait for semaphores is enabled |
| `$mainfile` | YES | name of the main file |
| `$curlist` | YES | name of the current list |
| `$curreport` | YES | name of the current report format |
| `$cursearch` | YES | name of the current search format |
| `$autopubs` | YES | true if Enable automatic publications is enabled |
| `$autosubs` | YES | true if Enable automatic subscriptions is enabled |
| `$receiveaevents` | YES | true if Enable receipt of Apple events is enabled |
| `$ccursor` | YES | current mouse cursor. Takes one of the following constants: `kcursArrow`, `kcursWatch`, `kcursIbeam`, `kcursCross`, `kcursHelp`, `kcursNogo`, `kcursDrag`, `kcursCopy`, `kcursMcopy`, `kcursVsplitter`, `kcursHsplitter`, `kcursOther`, or `kcursExamine` |
| `$fixedcursor` | YES | true if automatic changes to the cursor are disabled |
| `$width` | NO | returns the width of the Omnis window drawing area in pixels |
| `$height` | NO | returns the height of the Omnis window drawing area in pixels |

## Notes

For Windows 3.x, `$height` and `$width` return the dimensions of the Omnis window without the title and menu bar. For the Macintosh, they return the dimensions of the main screen under the menu bar.