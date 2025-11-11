(cid:73)(cid:32) Programming languages support modularity without necessarily supporting multitasking.

Currently, Omnis libraries are part of the client environment on two single-threaded
operating systems, Macintosh OS and Windows.  Omnis libraries are thus single-threaded:
you can share objects between libraries, but you can only execute one procedure at a time.

Design Library and External Objects
Omnis lets you load several libraries at once.  You then can select one library as the design library, the
current library to which most library related commands and tools applies.  By default, this is the first non-
extension library you open.

The Format Browser lists objects from the design library, as does the Library Tools window.  The Format
Browser also lists external objects, objects in libraries other than the design library that you have marked as
external (see the section above on making an object external).

Extension Libraries
Omnis lets you add features to its environment in several ways.  You can write programs and extend the
command list; see the Extending Omnis manual.  You can also design libraries that Omnis automatically
loads when you start up the system; these are extension libraries.

To load a library as an extension, you put it in the EXTERNAL directory for Windows or the Omnis
Extensions folder on the Macintosh.  When Omnis starts up, it looks in these directories for library files and
loads them. The order in which the libraries are loaded is undefined.  As Omnis opens each one, it runs the
STARTUP menu but does not install it.  Password processing is as usual.

