# Value Lists

Each file format, the hash variables, each set of format variables, and each set of local variables (one set for each entry on the procedure stack) has a values list. You can open this window in a variety of ways:

- Select the **Open Values List** option from a Format popup menu for a file format.

Omnis displays the Format popup menu whenever you right button/Option-click on a file format name or the entries in the Field names window.

You can also get the values list by selecting the name in the Format Browser object list, then clicking on the **Values List** pushbutton in the Format Browser tool bar.

For example, here is the values list for the file format `FAGENTS` showing the current values.

The values list displays the field name and value for each field in the selected file format or variable set. The left margin on each line shows the code for field breakpoints and so on and also acts as a Field popup menu for the field on that line. You can directly edit the values for fields with short text representations by clicking on the value or by pressing the Tab key when on the correct line.

Double-clicking on any line of the values list opens a value window for the field on that line.

In the top right corner of the values list, there is an **R** popup menu that has **Redraw**, **Show Full Value** and, for file formats, the individual format menu. **Redraw** includes any recent changes by redrawing the window. Omnis also removes fields that are no longer active from the active fields list. **Show Full Value** causes the bottom part of the window to become a scrolling field area in which you can view and edit the full value of the current field in the same way as for a value window. The Field popup menu (**F**) appears at the top right corner of the field area.

Omnis redraws a values list when it becomes the top window.