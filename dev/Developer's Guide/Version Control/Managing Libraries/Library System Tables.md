# Version Control System - Object and Library Management

## Object Removal

The VCS will only remove an object that belongs to no library and has no label.

If the object has a label, it becomes disassociated, as a small trash can icon in the lock field shows. If you build a project using a label, the object is still available for the build, even though the library in question may no longer associate with the object.

## Library System Tables

When you build a version library under version control, the VCS automatically builds the Library Preferences menu settings, color maps, font tables, and other library-specific settings in its repository. These library properties are collectively referred to by the VCS as the system tables. When you build a version of the library, the VCS does not automatically put these preferences into the library; you must check them in along with the rest of the format objects in your library.

### Updating System Tables

The VCS gives you two options for updating system tables: to update the tables directly or to copy another library's tables.

1. Open the library in the Format Browser
2. Click on the library name to select the library, then click again, drag the library to the tool bar, and drop it on top of the Check-in pushbutton

If the library exists in the VCS, the VCS updates its preferences without confirmation. If the library does not exist, the Choices window appears prompting you to choose the libraries to update with the tables in the dropped library.