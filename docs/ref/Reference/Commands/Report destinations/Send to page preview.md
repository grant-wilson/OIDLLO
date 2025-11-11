# Send to page preview

This command sends report output to a page preview screen, allowing the final page layout to be checked before printing. On small screens, the text is Greeked (each character represented by a dot). A Print popup menu (displayed as a bold P in the top-right corner) is installed when the report is printed to screen, providing options to print the current page or the entire report.

**Platform:** All

**Parameters:**
- Do not wait for user
- Hide until complete
- Title/left/top/right/bottom
- /STACK
- /CENTER

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Send to page preview [([Do not wait for user][,Hide until complete])] [{[report-title[/left[/top[/right[/bottom]]]]][/STACK][/CENTER]}]
```

## Description

The `Do not wait for user` option allows subsequent procedure lines to execute or allows the user to perform other tasks without closing the report. The default behavior grays out all menus while a screen report is displayed. This option is useful when you want to have several reports on screen for reference while doing other work with the library. Without this option, the user must close the window before anything else can be done. The number of open screen reports is limited by the operating environment. Under Windows, refer to the OMNIS.INI settings if you are prevented from opening enough report windows.

The `Hide until complete` option suppresses the output until the entire report is ready. Normally, parts of the report can be viewed before all records have been prepared.

### Title and Position

The text parameter allows you to give each report a window title and control its position. Left/top/right/bottom values are used to fix the positions of the four corners to screen pixel resolution. The `/STACK` parameter offsets the top left-hand corner from the last report window, and `/CENTER` positions the report in the middle of the screen.

If `Send to page preview` is used in a reversible command block, the command is reversed when the procedure containing the block terminatesâ€”the report destination reverts to its former setting.

Changing the window size will mean that the window shape and size no longer reflect the paper size.

## Examples

```omnis
Send to page preview {My Report/20/20/300/300}
Print report
Send to page preview {My Report/CENTER}
```