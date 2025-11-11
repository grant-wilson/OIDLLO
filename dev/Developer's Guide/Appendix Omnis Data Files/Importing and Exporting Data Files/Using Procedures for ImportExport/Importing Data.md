# Importing Data

When data is imported using a procedure, fields are read from the import file and stored in the fields of a window, in the same way as data is entered manually. The first task is to design a window that specifies the fields where the data is to be stored.

## Field Order and Mapping

The field numbers in the window design screen determine how the data is stored: each field is read from the import file into the window fields in the order in which it was stored. 

- If there are too many fields on the window, the extra ones are left empty
- If there are too few fields on the window, fields in the import file are lost
- If you want to skip one of the fields in the middle of a block of fields, place a hash variable on the window in its position

## Import Procedure

Once you have the window ready for the data import, a procedure reads the data from the file into the window in much the same way as you would enter it from the keyboard. When the end of the file is reached, the flag is cleared and the `While` loop terminates. `Import data` acts like `Enter data` but takes its input from the file.