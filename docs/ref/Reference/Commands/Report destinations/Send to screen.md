# Send to screen

Sends the output of the current report to the screen display.

**Platform:** All

**Parameters:**
- Page for screen
- Do not wait for user
- Hide until complete
- Title/left/top/right/bottom/STACK/CENTER

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Send to screen [([Page for screen][,Do not wait for user][,Hide until complete])] [{[report-title[/left[/top[/right[/bottom]]]]][/STACK][/CENTER]}]
```

## Description

This command sends the output of the current report to the screen. The screen report uses the appropriate fonts and page size, but ignores the margins. The Print popup menu (a bold P in the top-right corner) is installed when the report is printed to the screen. The menu provides the following options:

- **Show Paged Report** - repaginates for screen-length pages
- **Open Page Preview** - for the current report
- **Print Page** - prints the current page
- **Print Report** - sends the report to printer

### Page for screen

The `Page for screen` option paginates the report for screen-length pages.

### Do not wait for user

The `Do not wait for user` option allows subsequent procedure lines to execute or allow the user to do other things without closing the report. The default behavior is to gray out all menus while a screen report is displayed. You may want to have several reports on the screen for reference while doing some other work with the library. Without this option, the user must close the window before anything else can be done. The number of open screen reports is limited by the operating environment. Under Windows, you should refer to the OMNIS.INI settings if you are prevented from opening enough report windows.

### Hide until complete

The `Hide until Complete` option suppresses the output until all the report is ready. Normally, parts of the report can be viewed before all the records have been prepared.

### Title and Position

The text parameter allows you to give each report a window title and to control its position. Left/top/right/bottom values are used to fix the positions of the four corners to screen pixel resolution. The `STACK` parameter offsets the top left-hand corner from the last report window and `CENTER` positions the report in the middle of the screen.

## Examples

```omnis
Send to screen {My Report/20/20/300/300}
Print report
```

```omnis
Send to screen {My Report/CENTER}
```

## Notes

If `Send to screen` is used in a reversible command block, the command is reversed when the procedure containing the block terminates, that is, the report destination reverts to its former setting. The prompt for destination dialog sets the `Do not wait` option and clears all the others.

As with all scrolling fields in Omnis, screen reports can have panes. This allows you to split the window into panes and scroll each pane separately.