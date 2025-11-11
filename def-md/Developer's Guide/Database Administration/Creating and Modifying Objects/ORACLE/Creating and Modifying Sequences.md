Creating and Modifying Sequences
An ORACLE sequence is a sequential number generator that lets you generate a series of numbers to use,
for example, as row identifiers.

To create a sequence, select the
Sequences line in the object window
and click on the Create Object
pushbutton.  This displays the Create
Sequence window.
•  Enter the sequence name in the

Sequence Name field
•  Specify the starting value, the
increment/decrement value, the
maximum value, and the cache size
value and choose whether to
generate in order of request (see the
ORACLE documentation for what
all these mean)

Use the Show SQL pushbutton to
display the CREATE SEQUENCE
statement.  When you have defined your sequence,

•  Click on the Create pushbutton to create your sequence and close the window or click on Cancel to

close the window without creating the sequence

To modify the sequence, double-click on the name of the sequence in the object window.  The Alter
Sequence window is similar to the Create Sequence window above. It has additional radio buttons that let
you update or create a new sequence (change the name if you choose the latter).  It also changes the
Starting Value to Last Value.

