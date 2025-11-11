# Dropdown Lists and Combo Boxes

The combo box is a combination of the dropdown list and entry field and therefore has all the attributes of the entry field. You can use the down-arrow key to drop the list down, then use the arrow keys to move around the list. The Tab and Esc keys close the combo box, or you can click on a line with the mouse.

The dropdown list lets you open it with Alt-down-arrow (not just down-arrow).

> **Note:** This version of Omnis changes the behavior of dropdown lists and combo boxes to close automatically when you make a selection. Also, when you double-click on the list item, the underlying procedure does not receive a `#DCLICK` event. If you want to preserve the old-style behavior, which didn't close the list, set the `$v2combos` attribute of the library to `kTrue` before opening the window (see the dot notation section in Omnis Programming—Data Structures).

A popup list normally appears on the window as a shadowed field box; you can change the graphic appearance with the Picture button attributes in the 3D attributes group. The font for the text is the System font under Windows and Chicago on the Macintosh.

Omnis calls the field procedure for the list when you click or double-click on a line of the list.

# Table Fields

You define the visual appearance of the table field by placing fields such as entry, display, radio button, and check box fields within the bounding rectangle of the table field. By creating a table field with entry fields, you effectively create a spreadsheet-like object so the user can tab into the cells of the array.

## Creating a Table Field

- Define the first row of the table by creating the fields that display the data from the list
- Select the Table tool from the tools palette
- Drag the mouse to form a rectangle around the fields you want in the table
- Enter the name of the list and the table attributes in the tool box

## Table Attributes

Tables have some additional attributes:

- **Fixed left column**: Prevents left-hand column from scrolling horizontally when you use grid lines (see below)
- **Vertical scroll bar**: Display a vertical scroll bar to let the user scroll the list to view multiple rows
- **Table header**: Create a section at the top of the field that can hold a table name or title that does not scroll
- **Column header**: Create a section at the top of the field that can hold headings for the columns; the headings scroll horizontally with the columns
- **Row section**: Create a section for the rows of data; the section repeats for however many rows are in the underlying list