The Change Management System

This section describes the Change Management System (CMS), which automatically updates applications
over a network.

What is the Change Management System?

Imagine that you have a hundred workstations networked together, each running a copy of a large Omnis
library.  One day you need to change a single line in a procedure to fix a problem.  Now what?  You can
either send out a hundred disk sets, you can download the large library to every node in the network, or you
can use the Omnis CMS to have each node in the network automatically download a small patch, updating
itself with the change.

The CMS is a two- component Omnis application consisting of
q An Omnis library and associated repository database through which you manage your library files, and
q Startup code that you install into deployed libraries that lets them update themselves

The CMS stores objects and revisions to those objects in a repository database. When you modify your
master library and reimport it into the CMS, it compares each object to its previous version.  It detects
changed objects and saves the difference between the old and new objects in the repository.  When a user
next runs the library, it accesses the CMS repository and downloads the changes, updating itself rather than
requiring you to update it.

