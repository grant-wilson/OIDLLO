# List Value Window

The value window for a list behaves as a spreadsheet with the value for each line and column of the list. You can select a field value for a line and edit it. Values that allow a short text representation display in full, but Omnis truncates long character and national fields. Control characters convert to spaces. Picture and binary fields display as either "(empty)" or "(not empty)". List items show the number of lines in the list.

You can directly change individual column values capable of short text representation by clicking on a value or tabbing through the values for that line and entering the new text. A further tab or a click in the left margin enters the edited value into the field and removes the editing cursor.

The list window shows a "C" and an "S" in the left margin to denote the current line and the selected lines for the list, respectively. Right button/Option-clicking on the left margin opens a list line menu that you can use to change the current and selected lines as well as to clear, insert, and delete list lines.

Double-clicking on a value in the main list window opens a value window with a `lst(list name, line number, column name)` title. As usual, you can edit the value in this window. These windows close when you close the main list value window.

The value window for a local or format variable is only valid for as long as that variable exists. Value windows that no longer correspond to existing variables close whenever procedures stop executing.

## Active Fields

The active fields list is a special values list containing those fields marked as an active field using the Field popup menu or those fields with a Breakpoint or Store min and max set. You open the active fields list from the debugger Options menu. Whenever procedures stop executing, Omnis redraws the active fields list.