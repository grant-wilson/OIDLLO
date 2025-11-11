q Data Field

toggles type of field from picture to data field

q Picture Field

toggles type of field from data to picture field

q Delete

deletes the field

The dropdown list lets you choose which group of attributes you want to see in the window:  General,
Formatting, Movement, or Totaling.  If you press the Data Field button, you see all of these groups; if you
press the Picture Field button, you see only the General and Movement groups, since formatting and
totaling are irrelevant to picture fields.

General Attributes
General attributes let you control the general behavior and appearance of the data or picture field.

q Data Field Name

the file format field name for the data to print

(cid:112)(cid:32) You can use the Field Names window to get a list of file format fields; type F9/Cmnd-9 to

see this window if it doesn't appear automatically.

q Calculated

whether the field derives from a calculation or a file format field; if calculated, you can leave the Data

Field Name empty unless you need the value elsewhere in the report, in which case you should put a
hash variable to which to assign the value into the Data Field Name

q Invisible

whether to print the value or not; you use this to make the value available in calculations

q No line if empty

if the field has no value, don't print the line; this lets you have variable-sized Record sections, useful
especially for multiple-line sections such as address labels

q Skip section if empty

if the field has no value, don't print the rest of the Record (or Positioning) section

q Auto find

the field is a foreign key used to match to a separate data file; not used in client/server reports

q Duplicates blank

suppresses printing of duplicate values within a sort field break, so that the report only shows a single
value for several records instead of repeating the value

q Zero shown empty

displays zero values as blanks

q Show nulls

displays fields with no value using the text "NULL"

q Show like (123.4)

displays negative numeric fields with parentheses instead of a minus sign ("-")

