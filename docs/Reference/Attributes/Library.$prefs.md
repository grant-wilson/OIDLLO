```markdown
# Library.$prefs

## Notation

```omnis
[$root.]LIBRARYNAME.$prefs.Attribute
```

## Description

The `$prefs` object contains library preference attributes that control the behavior of an Omnis library. Each library has its own set of preferences. For example, `$dateformats` is the group containing the date format table for the library. Many of the library preferences take a true or false value that you can set to enable or disable the option.

Omnis will not generate the events associated with `$keyevents`, `$rmouseevents`, `$mouseevents`, and `$statusevents` unless you set the library preference to true. On windows with more than 10 fields, for example, turning on `$statusevents` can cause performance problems.

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$exportedquotes` | YES | true if Enclose exported text in quotes option is enabled |
| `$sharedpictures` | YES | true if Shared picture format option is enabled |
| `$uniquefieldnames` | YES | true if Unique field names option is enabled |
| `$mixedfieldnames` | YES | true if Mixed case field names option is enabled |
| `$sensitivefieldnames` | NO | true if Case sensitive field names option is enabled (you can assign values to this attribute if `$mixedfieldnames` is turned on) |
| `$sensitivefilenames` | YES | true if Case sensitive file names option is enabled |
| `$windowfonts` | NO | group for the window font table; the font name of each member in this group is represented by `$fontname` |
| `$reportfonts` | NO | group for the report font table; `$fontname` represents the font name of each member in this group |
| `$colors` | NO | group for the color table; `$rgb` represents the rgb value of each group member |
| `$dateformats` | NO | group for the date format table |
| `$keyevents` | YES | option to activate #KEYPRESS, #KEY, and #SKEY events |
| `$mouseevents` | YES | option to activate mouse events #MOUSEENTER, #MOUSELEAVE, #MOUSEUP, #MOUSEDOWN, and #HOLD |
| `$rmouseevents` | YES | option to activate right mouse events #RMOUSEUP and #RMOUSEDOWN |
| `$statusevents` | YES | option to activate #SHOWN, #HIDDEN, #ENABLED, and #DISABLED events |
| `$radiobuttonsize` | YES | size of the circular radio button graphic |
| `$checkboxsize` | YES | size of the square check box graphic |
| `$autoscroll` | YES | true if the scroll thumb updates the window while scrolling on the Windows platform |
| `$visondonotgray` | YES | keeps disabled buttons visible when do not gray attribute is set |
| `$colormap` | NO | group representing the format #COLORMAP |
| `$colorlookup` | NO | lookup value into the current palette |
| `$v2combos` | YES | true if combo boxes and dropdown lists have Omnis 7 version 2 behavior |
| `$canfocus` | YES | determines whether buttons, check boxes, radio buttons get the focus on an open user-defined window; it must be set before the window is opened to have any effect. It takes the values kPlatformdefault, kNofocus, kFocus |
| `$sqlstripspaces` | YES | true if trailing spaces are stripped from retrieved character columns |
| `$screencoordinates` | YES | true if `$hscale` and `$vscale` scale the open windows |
| `$hscale` | YES | horizontal scale factor of window when `$screencoordinates` is set |
| `$vscale` | YES | vertical scale factor of window when `$screencoordinates` is set |
| `$fontscale` | YES | true if font scaling occurs when `$screencoordinates` is true |
```