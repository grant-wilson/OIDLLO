Setting Up the Project

The VCS adds the project to Omnis.  A project is a set of libraries, each of which contains a set of objects.
The VCS works with one project at a time, and the VCS keeps each project in its own repository database.
This database can be a server database (SQL Server and ORACLE only) or an Omnis data file.

(cid:112)(cid:32) You will generally find it better to work with a server database.  Omnis SQL has no

transaction management facilities and can therefore be less reliable in complex, multi-user
situations.

(cid:83)(cid:32) If you have a project under version control in version 2 of Omnis, you must build your
libraries and check them into a fresh version 3 VCS repository.  The formats of the two
repositories are incompatible, and there is no way to convert them automatically.

To start working on a project, you need to set up the VCS repository and the Supervisor user for the project.
To do this, you need to do the following:
q Identify the database for the repository

q Let the VCS set up the repository database tables
q Set up the Supervisor user
q Put the project libraries under version control

