q Clear Format

deletes all lines in the search format so that a new search can be designed.

The Search Design Window

Each line in the main window is numbered and is used to build up a series of comparisons to test each
record in the file.  If the record passes the tests, it is selected for display or printing in a report, and so on.  If
the record fails the test, it is passed over and the next one tested.  A line of the search format can be a
comparison, a calculation, or a logical AND or OR.

A comparison line consists of three elements:  a comparison field, a comparison type such as equal to, and a
comparison value.  It takes the specified field in each record and compares it with the value entered in the
comparison value box.  To enter a comparison:
•  Click or Tab to the Comparison field box
•  Enter a field name or select one from the Field names window by double-clicking on it
(cid:73)(cid:32) Press F9/Cmnd-9 to display the field list if your program has not been set up to display it

automatically.

•  Click on an option in the comparison type box
•  Tab to or click in the comparison value box and enter the text for the comparison
(cid:73)(cid:32) The characters typed into the comparison value box are read as a text string.  Square
brackets can be used to cause Omnis to evaluate the contents of a field, for example,
[FIELD2].  Quotation marks around text strings should not be used unless within square
brackets, for example, [con('ab',FIELD2)]

Press Enter when the comparison value has been entered

The search line displays the comparison line like this:

