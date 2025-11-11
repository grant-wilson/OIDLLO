Converting Omnis 7 Applications

When you convert an Omnis 7 version 1 library file (including those files which are the result of using the
conversion utilities on the Omnis 3 and Quartz versions) or an Omnis 7 version 2.0, 2.1, or 2.2 library file
to an Omnis 7 version 3 library file, you should know about the following features.
(cid:73)(cid:32) Also, you should be aware that Omnis converts a format object when you first use it, not
when you open the library.  You may find the first time you open a window after
converting, for example, it opens very slowly; from then on, it should perform normally.

Version Control System

If you have libraries in a version 2 VCS repository, you must build library files using the VCS, then check
in the format objects to a new version 3 repository.  The two repository formats are incompatible, and there
is no way to convert the libraries automatically.

SQL

Omnis converts Omnis SQL statements to use the new syntax in version 3.

