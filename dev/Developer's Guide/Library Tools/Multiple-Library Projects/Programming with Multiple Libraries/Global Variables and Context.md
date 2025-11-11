# Open Library Command

The procedure command `Open library` has options that let you either close all the existing open libraries or add the new library. Additionally, there is an option to prevent Omnis from calling the `STARTUP` procedure of the new library.

Only the first library installs the `STARTUP` menu. When you open additional libraries, Omnis does not automatically install their `STARTUP` menus.

## Password Handling

If you supply a password as a parameter in the `Open library` command, the usual Password dialog does not appear. An invalid password displays the dialog, asking for the right password. If you don't supply a valid password and close the dialog, the `Open library` command fails and returns a false flag.

# Programming with Multiple Libraries

## Referring to Objects in Other Libraries

If you refer to an object in a different library in a procedure, you have to preface the object name with the library name. The library name is the file name of the library with its path and extension removed. For example, you refer to the library in the file `C:\LIBS\TOURS.LBR` as `TOURS`.

The `Open library` command also lets you set an alternative name for the library.

## Global Variables and Context

A global variable in Omnis is a variable shared between all the open libraries. This is similar to global variables in most programming environments. Omnis, as with most modern programming languages, is moving away from the use of global, shared data to modular, encapsulated data. Using global variables means you couple your libraries tightly together, making it that much more difficult to change and reuse.