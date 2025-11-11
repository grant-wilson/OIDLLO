# Window Closing and Validation

```omnis
If (#CLOSE&(sys(51)=''))
   Yes/No message {You will cancel your last edit if you close the window: Continue?}
   If flag false
      SNA remain on current field
   End If
End If
```

# Palette Windows

Palette windows are windows that Omnis always draws on top of standard windows and that usually contain pushbutton areas and icons. The palette window often lets the user trigger functions for manipulating data across a number of standard windows. By displaying this palette of controls all the time, your library presents a uniform user interface for all data entry windows.

When you click a control button or icon on the palette window, its procedure should run and the original window remains on top. Although palette windows are on top of standard windows, the standard windows remain on top for events such as mouse clicks. When you click in the palette windows, you don't trigger any `#WCLICK` or `#TOTOP` events for the standard windows, and the window ordering (in `sys(50)` and so on) does not change.

There are effectively two separate stacks of windows: one for palette windows and one for standard windows. Clicking between windows in the same stack generates the usual `#WCLICK` and `#TOTOP` events.