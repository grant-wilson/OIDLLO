Screen Reports
When you display reports on the screen, you can use various window features to view the report and print it,
and you can deal with several reports on screen at the same time through procedure commands.

You can use the horizontal and vertical scroll bars to view the report, and the Page up, Page down, and
arrow keys as well.

The P popup menu lets you select several options:

q Show paged report

a toggling option that causes the vertical scroll bar to work in
screen-length pages rather than lines

q Open page preview

lets you check page layout before printing

q Print page

sends the current page to the current printer

q Print report

send the entire report to the current printer

(cid:73)(cid:32) From a screen report, the formatting of right-justified text is not very accurate since the

character widths are based on the screen fonts, not the printer fonts.

You can have more than one screen/page preview report open at a time.  The Send to screen command takes
a number of parameters which allow you to position, size, and manage the interaction of the user with
multiple screen windows.

The parameter Do not wait for user allows you to display more than one report window.  Normally, you
must close each report window displaying the next report, but not if you choose this option.  The operating
environment restricts the number of open screen reports you can open at the same time; if you get an error
message on opening another screen report, close some reports and try again.  Under Windows 3.1 the
HandleCount value in OMNIS.INI affects the number of screen reports that you can open at once.

By default, Omnis displays a screen report window as soon as it has prepared the first page or so of data.
The Hide until complete parameter allows Omnis to finish preparing all the data before the window
appears.  This is not relevant for client/server reports.

The Send to screen command takes a text string that can include square bracket notation specifying the title,
position and size of the window.  The general form of the command is:

Send to screen { Title/left/top/right/bottom/STACK/CENTER }

where /left/top/right/bottom are the coordinates of the edges of the screen report in screen pixels.

The /STACK option causes each screen report window to open with the same size and slightly offset from
the last.  The parameter /CENTER centers each window relative to the monitor display area.

See Send to screen in the Omnis Reference manual.

