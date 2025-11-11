Developing Client/Server
Applications in Omnis

An Overview of Omnis Application Architecture

An application is a computer program you run to do a series of related tasks.  Omnis is a software system
that lets you build and run applications on multiple platforms (operating systems) without change.  Omnis
focuses on the development of client/server applications.

Client/Server Computing and Omnis

Client/Server computing breaks programs into two parts, one part on your local workstation—the client—
that requests data and the rest on one or more server machines that supply the data.  Omnis gives you an
easy way to build graphical user interfaces for the client.  It also lets you connect easily to servers using
standard database software.

This manual takes you through all the parts of Omnis you will need to build a complete client/server system.

This section presents the overall structure of Omnis, as shown in the accompanying figure.  Client
components include

q Application library files, collections of objects stored in a single file
q Local data files, files that contain data stored on the workstation
q The Omnis program, the executable file that implements the Omnis system
q The support libraries (Workbench, VCS, CMS), library files that provide specific services to Omnis

developers

q Extensions (both Omnis- and user-supplied), programs external to Omnis that provide specific services

to Omnis library objects

Server interface components include
q Data access modules (DAMs) that let you connect to server software
q Network interface software that mediate the client server connection
q Server support software that implements the database server
q Databases, storage on the server containing the data you want to use

Data File

Omnis

l

e
u
d
o
M
A
D

AAAA

AAAA

AAAA

AAAA

AAAA

AAAA

Omnis

AAAA

AAAA

AAAA

AAAA

AAAA

AAAA

AAAA

AAAA

AAAA

AAAA

AAAA

AAAA

AAAA

AAAA

An Omnis Application
Window

Extension

Network Support Software

Database

Server

Database

Working in the
application, you
interact with the
Omnis runtime
system (part of the
Omnis program) to
enter events, actions
that have some
significance within
Omnis, such as
mouse clicks or key
presses. Your library
files interpret these
events and, with the
Omnis program and
extensions to it, do
the work of the
application.  Your
libraries request data
from the server
through DAMs and
the client/server
software of your
choice.

Server Support Software

Library

Workbench

