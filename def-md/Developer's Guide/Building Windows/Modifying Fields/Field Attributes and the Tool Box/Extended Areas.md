Extended Areas
If you are willing to write your own C or C++ programs, you can interface to them through the extended
area, which lets you do whatever you want in a rectangular area of the screen.  You can store the contents of
an extended area in a database blob, as with graphics, by putting the field name in as the Data Field Name.
An extended area also has an Object Name.

Extended areas also provide you with the graphics capabilities of Omnis through the graphics commands;
see Graphics.  These commands build graphs and charts to your specifications in an extended area.

Extended areas have the standard Tab Order, Invisible, Active, and Enabled attributes.  As well, you can
specify a series of options to pass to the program that controls the extended area through a series of check
boxes and a list.   There is also a Calculation field that lets you compute the value of the field through an
Omnis expression.

When you click or double-click on an extended area, Omnis calls the extension code with a standard set of
parameters, including the set of events.  When the extension returns control to Omnis, Omnis then calls the
field procedure for the extended area and proceeds with the regular event loop.

See the Extending Omnis manual for more information about extended area calls and programming for
extended areas and Omnis extensions.

