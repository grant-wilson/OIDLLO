Designing a Client/Server
Omnis Application

Application Design

As with any programming system, Omnis application programming will benefit from a set of conventions
and standards for design and coding.  This chapter introduces a set of such standards.
(cid:73)(cid:32) These standards are meant as a guideline for effective development in Omnis.  Please feel

free to change them to suit your own needs; none are required to produce good Omnis
applications.  The standards do tell you where the issues are that you need to look at to
form your own design and coding standards for Omnis development.

Object Naming Conventions

There are several different kinds of objects that have names in an Omnis library.  You can use naming
conventions for these objects to make the purpose of the object clearer, to enhance readability of your
procedures, and to group objects in the various lists of objects in the system.

First, you should prefix your format objects with a single letter followed by an
underscore that identifies the type of format object:
(cid:73)(cid:32) There is a special menu object, STARTUP, which does not
follow these conventions.  If you have a STARTUP menu
object, it must have the exact name “STARTUP”.

Window
File Format
Report
Menu
Search

W_
F_
R_
M_
S_

For windows, you will find it makes sense to add a letter to the prefix W_ that identifies the type of window.
Here are some suggested window types and prefixes:

(cid:73)(cid:32) These types are only

suggestions; you
should categorize the
windows into groups
that make sense for
your development
process.  You can
categorize reports,
menus, and searches
in a similar way.

WA_

WE_
WD_
WL_
WP_
WT_

W_

Administration window for maintaining the
application
Entry window for entering data
Dialog window
List window that primarily displays a list
Palette window
Template window that you use to create new
windows quickly that have a set of standard
procedures and the like
Doesn’t fall into the above categories

File formats have fields with names.  Omnis by
default requires unique field names, though you
can change this with the Omnis File>>Omnis
Preferences>>Options dialog.  Unique names
make programming easier in Omnis, though the
general practice in client/server programming
with SQL does not require unique names.  If you
choose to use unique names, one approach to
unique naming is to add a two-or-three letter
prefix to your field names to indicate to which file
format the field belongs.  For example, if you have
an F_Customers file format, you could use the C_
prefix for each of the fields in the format:

C_CODE
C_TITLE
C_FNAME
C_LNAME
C_ADDRESS1
C_ADDRESS2
C_TOWN
C_COUNTY_STAT
C_COUNTRY
C_POSTZIP
C_TEL

Company identifier
Contact title
First name of contact
Last name of contact
Street address
Further address
Town
County or state
Country
Postal code or ZIP code
Telephone

You can prefix menus with MN_, or choose a different second letter to indicate the type of menu:  MI_ for
menus you can install, MH_ for hierarchical, or MP_ for popup, if that makes sense.

You should also develop a set of prefixes for variables in procedures.

LBR_
FV_
LV_
PAR_

Library variables
Format variables
Local variables
Parameters

Some programmers find it helps the readability of the code to add data
type information to the name as well.  For example, if you have a local
list variable, you could prefix it with LV_LI_, where LV_ means local
variable and LI_ means list.  You can then immediately see that a
variable is a list (string, number, or whatever), and the variables group

together in lists of variables.

(cid:112)(cid:32) Prefixing variables that correspond to fields can help you distinguish the variable from the

field.  See Client/Server Programming for a complete discussion of the relative uses of
field format fields and variables in Omnis procedures.

(cid:83)(cid:32) You should not use spaces in any internal object names in Omnis if you are going to be

using SQL.  The SQL language does not accept blanks in names, and because Omnis
generates SQL in various places using internal object names, you can quickly run into
trouble if you include blanks in those names.

